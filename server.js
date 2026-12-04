#!/usr/bin/env node
'use strict';
// Nena Nails static site + /open funnel pixel + /contact -> Brevo HTTP API relay
// (Railway egress kills SMTP 2026-11-13; api.brevo.com/v3 over 443 works).
// /open is instrumented: t=<slug>-<touch> tag recorded to stdout for funnel harvest.
const http = require('http');
const fs = require('fs');
const path = require('path');
const { URL } = require('url');

const PORT = process.env.PORT || 8080;
const PUBLIC_DIR = path.join(__dirname, 'public');
const BREVO_KEY = process.env.BREVO_API_KEY || '';
const LANE_MAILBOX = 'jarvis+websites@onsmalltalk.com';
const MAX_BODY = 64 * 1024;
const TAG_RE = /^[a-z0-9-]{1,80}$/;
const MIME = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8', '.txt': 'text/plain; charset=utf-8',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
  '.svg': 'image/svg+xml', '.gif': 'image/gif', '.webp': 'image/webp',
  '.ico': 'image/x-icon', '.woff2': 'font/woff2',
};

function serveFile(res, filePath, extraHeaders) {
  const ext = path.extname(filePath).toLowerCase();
  const headers = Object.assign({ 'Content-Type': MIME[ext] || 'application/octet-stream' }, extraHeaders || {});
  fs.readFile(filePath, (err, data) => {
    if (err) return notFound(res);
    headers['Content-Length'] = data.length;
    if (ext === '.html') headers['Cache-Control'] = 'no-cache';
    res.writeHead(200, headers);
    res.end(data);
  });
}

function notFound(res) {
  fs.readFile(path.join(PUBLIC_DIR, '404.html'), (err, data) => {
    res.writeHead(err ? 404 : 404, { 'Content-Type': 'text/html; charset=utf-8', 'X-Robots-Tag': 'noindex, nofollow' });
    res.end(err ? '<h1>404</h1>' : data);
  });
}

// 1x1 transparent GIF
const PX = Buffer.from('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==', 'base64');

const server = http.createServer((req, res) => {
  let u;
  try { u = new URL(req.url, 'http://localhost'); } catch (e) { return notFound(res); }
  const pathname = decodeURIComponent(u.pathname);

  if (pathname === '/healthz') { res.writeHead(200, { 'Content-Type': 'text/plain' }); return res.end('ok'); }

  if (pathname === '/open') {
    const tag = (u.searchParams.get('t') || '').slice(0, 80);
    const safe = TAG_RE.test(tag) ? tag : 'untagged';
    const ip = (req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'na';
    // canonical OPEN JSON line = funnel_aggregate format (t_cad1f16e 2026-11-28)
    console.log("OPEN " + "nena-nails" + " " + JSON.stringify({ t: safe, ip: ip, ua: (req.headers["user-agent"] || "").slice(0, 60), ts: new Date().toISOString() }));
    res.writeHead(200, {
      'Content-Type': 'image/gif', 'Content-Length': PX.length,
      'Cache-Control': 'no-cache, no-store, no-transform', 'X-Robots-Tag': 'noindex',
    });
    return res.end(PX);
  }

  // canonical CLICK line: funnel_aggregate parses CLICK <label> {json}; c = utm_content (t_cad1f16e 2026-11-28)
  if ((req.url || "").indexOf("utm_") !== -1 && (req.method === "GET" || req.method === "HEAD")) {
    const cq = u.searchParams;
    console.log("CLICK " + "nena-nails" + " " + JSON.stringify({ c: (cq.get("utm_content") || "").slice(0, 120), path: pathname.slice(0, 100), ua: (req.headers["user-agent"] || "").slice(0, 60), ts: new Date().toISOString() }));
  }
  if (pathname === '/contact' && req.method === 'POST') {
    return readForm(req, res);
  }
  if (pathname === '/contact' && req.method !== 'GET') {
    res.writeHead(405, { 'Allow': 'GET, POST' }); return res.end();
  }

  let p = pathname === '/' ? '/index.html' : pathname;
  if (!path.extname(p)) p += '.html';
  const resolved = path.normalize(path.join(PUBLIC_DIR, p));
  if (!resolved.startsWith(PUBLIC_DIR + path.sep) && resolved !== path.join(PUBLIC_DIR, 'index.html')) return notFound(res);
  serveFile(res, resolved, { 'X-Robots-Tag': 'noindex, nofollow' });
});

function readForm(req, res) {
  let body = '';
  let overflow = false;
  req.on('data', (c) => { body += c; if (body.length > MAX_BODY) { overflow = true; req.pause(); } });
  req.on('error', () => { res.writeHead(400); res.end(); });
  req.on('end', () => {
    if (overflow) { res.writeHead(413, { 'Content-Type': 'text/plain' }); return res.end('too large'); }
    let fields = {};
    try {
      const params = new URLSearchParams(body);
      for (const [k, v] of params.entries()) {
        if (['name', 'phone', 'email', 'message'].includes(k) && typeof v === 'string') fields[k] = v.slice(0, 4000);
      }
    } catch (e) { }
    if (!fields.name || !fields.message) { res.writeHead(400, { 'Content-Type': 'text/plain' }); return res.end('name and message required'); }
    deliver(fields).then((ok) => {
      if (ok) { res.writeHead(303, { 'Location': '/thanks' }); res.end(); }
      else { res.writeHead(502, { 'Content-Type': 'text/html; charset=utf-8' }); res.end(FAIL_HTML); }
    });
  });
}

const FAIL_HTML = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Message — Nena Nails</title><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><link rel="stylesheet" href="/style.css"></head><body><main class="inner" style="padding:80px 24px"><h1 style="font-size:28px">The desk line is busy</h1><p>Your message didn\u2019t go through. Call <a href="tel:+190****8703">(908) 768-8703</a> or use the <a href="https://book.heygoldie.com/Nena-Nails-10bd97955eb0">booking page</a> and we\u2019ll take you from there.</p></main></body></html>';

function deliver(fields) {
  if (!BREVO_KEY) return Promise.resolve(false);
  const fromEmail = /^[^@\s]{1,64}@[^@\s]{1,120}$/.test(fields.email || '') ? fields.email : LANE_MAILBOX;
  const subject = `Nena Nails site inquiry: ${fields.name.slice(0, 60)}`;
  const text = `Name: ${fields.name}\nPhone: ${fields.phone || '-'}\nEmail: ${fields.email || '-'}\n\n${fields.message}`;
  const html = `<p><b>Name:</b> ${escHtml(fields.name)}</p><p><b>Phone:</b> ${escHtml(fields.phone || '-')}</p><p><b>Email:</b> ${escHtml(fields.email || '-')}</p><hr><p>${escHtml(fields.message).replace(/\n/g, '<br>')}</p>`;
  const payload = {
    sender: { name: 'nena-nails-demo.up.railway.app', email: 'jarvis+websites@onsmalltalk.com' },
    to: [{ name: 'Nena Nails desk', email: LANE_MAILBOX }],
    replyTo: { name: fields.name.slice(0, 60), email: fromEmail },
    subject, textContent: text, htmlContent: html,
  };
  return fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': BREVO_KEY, 'Content-Type': 'application/json', 'Accept': 'application/json' },
    body: JSON.stringify(payload),
  }).then((r) => r.ok).catch(() => false);
}

function escHtml(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

server.listen(PORT, () => console.log(`nena-nails server on :${PORT}`));
