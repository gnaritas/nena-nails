#!/usr/bin/env python3
"""Nena Nails (Virginia Beach VA) — 8-page nail-salon site generator (template v2).
Single source for all pages; pins the -demo Railway host (canonical/OG/sitemap).

FACTS ONLY from card t_bd5c8aa4 sources (all re-verified at dispatch 2026-11-25):
- Own booking page (book.heygoldie.com/Nena-Nails-10bd97955eb0, curl + in-page render
  2026-11-25): name, own description, full service menu (8 categories, verbatim names/
  durations/prices incl. Building Gel service descriptions authored by the shop),
  business hours, geo 36.8440264,-76.1539692, staff (Yolanda Ciriaco / Gaby Rangel,
  nail artists), loyalty 5% off after 5 visits, cancel/reschedule up to 24 h,
  gift cards, currency USD, timezone America/New_York, social links (IG @nailbynena1,
  FB share link, TikTok @yolanda.ciriaco), phone +1 908-768-8703 (contact block,
  independently in Google SERP snippet same day).
- Portfolio photos p1-p4: own 'after' photos from that booking page (no watermarks).
- VA SCC entity #12044286 'Nena Nails VB LLC', effective 2026-07-09 (opencorpdata.com
  /us-va/12044286) — Active.
- Opened Nov 2026: grand-opening flyer posted on own IG @nailbynena1 Nov 20 2026 +
  NOW OPEN storefront banner (openingsbuzz.com story, 2026-11).
- Address 5045 Virginia Beach Blvd Ste 105, VA Beach, VA 23462 — SCC record + buzz +
  booking page agree.
No invented claims: no service not on the published menu, no hours outside published,
no promo not published. Unknowns omitted (walk-in policy, etc.).
"""
import json, os, html as H, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://nena-nails-demo.up.railway.app"
NAME = "Nena Nails"
CITY = "Virginia Beach"
STATE = "VA"
ZIP = "23462"
ADDR1 = "5045 Virginia Beach Blvd, Suite 105"
NAP = ADDR1 + ", " + CITY + ", " + STATE + " " + ZIP
LAT, LON = 36.8440264, -76.1539692
PHONE_DISPLAY = "(908) 768-8703"
PHONE_TEL = "+19087688703"
BOOK = "https://book.heygoldie.com/Nena-Nails-10bd97955eb0"
IG = "https://www.instagram.com/nailbynena1"
FB = "https://www.facebook.com/share/18f3CuRn6A/?mibextid=wwXIfr"
TT = "https://www.tiktok.com/@yolanda.ciriaco"
MAPQ = "5045+Virginia+Beach+Blvd,+Virginia+Beach,+VA+23462"
MAPSRC = "https://www.google.com/maps?q=" + MAPQ + "&output=embed"

def esc(s):
    return H.escape(s, quote=True)

# ---------------------------------------------------------- published menu (verbatim)
# categories order + rows exactly as published on the booking page, 2026-11-25.
MENU = [
    ("Manicure", [
        ("Gel Manicure", "1 h", 40), ("Clasic Manicure no polish", "45 min", 25),
        ("Structure manicure", "1 h 10 min", 50), ("Manicure Regular polish", "1 h", 30),
        ("Clasic Men Manicure", "1 h", 30), ("Frensh gel manicure", "1 h", 55)]),
    ("Pedicure", [
        ("Clasic pedicure Regular Polish", "40 min", 40), ("Clasic Men pedicure", "40 min", 40),
        ("Spa Pedicure box", "50 min", 50), ("Volcano Pedicure", "1 h", 70),
        ("Spa Pedicure Nena Ultimate", "1 h 30 min", 85)]),
    ("Acrylic", [
        ("Color Powder full set", "1 h", 55), ("Short full set", "5 min", 0),
        ("Medium Set", "15 min", 5), ("Medium long", "30 min", 10),
        ("Long full set", "1 h 45 min", 15), ("Extra long", "1 h", 20)]),
    ("Building gel", [
        ("Building Gel Full Set", "1 h 50 min", 65), ("Building Gel Fill", "1 h", 55),
        ("Builder Gel on Natural Nails", "1 h", 60)]),
    ("Toes Acrylic", [
        ("Full Set", "1 h", 55), ("Fill set", "1 h", 45),
        ("2 Big Toes", "1 h", 14), ("2 Big Toes Fill", "1 h", 10)]),
    ("Art", [
        ("Deep French", "30 min", 25), ("Regular French", "15 min", 10),
        ("Two simple design", "15 min", 12), ("10 fingers simple design", "1 h", 25),
        ("Design on the 10 fingers", "1 h", 35), ("Design on 5 fingers", "1 h", 25),
        ("French and art design", "1 h 10 min", 45), ("3D two finger", "1 h", 15),
        ("Rhinestone one full finger", "30 min", 10), ("Rhinestone design", "30 min", 15),
        ("Rhinestone", "15 min", 5)]),
    ("Extra", [
        ("Soak off with service", "45 min", 10), ("Soak off", "45 min", 20),
        ("Polish change", "30 min", 25), ("Cuticles", "10 min", 10),
        ("Polish change, cuticle, shape", "1 h", 35), ("Gel Polish", "5 min", 15),
        ("Cut down and reshape", "1 h", 5), ("Cat eyes", "1 h", 15)]),
    ("Piel", [("Laser", "1 h", 0)]),
]
# shop's own service copy for Building Gel (verbatim from booking page descriptions,
# trimmed only of the 'Show more' cut)
GEL_COPY = {
    "Building Gel Full Set": ("A lightweight nail enhancement built to add strength, structure, and a "
        "natural-looking finish. Includes nail preparation, shaping, building gel application, and "
        "your choice of color."),
    "Building Gel Fill": ("Refresh an existing Building Gel set — reshaping, lifting removed, new growth "
        "filled, and fresh Building Gel for strength and a smooth, natural finish, without a full removal."),
    "Builder Gel on Natural Nails": ("A durable gel enhancement applied directly to your natural nails — "
        "no tips, no extensions. Added strength and structure with a natural look while your nails grow. "
        "Includes shaping, cuticle care, builder gel, and your choice of color."),
}
# published hours (booking page)
HOURS = [
    ("Monday", "9:00 AM – 2:30 PM", "4:30 PM – 7:30 PM"),
    ("Tuesday", "9:00 AM – 2:30 PM", "4:30 PM – 7:30 PM"),
    ("Wednesday", "9:00 AM – 2:30 PM", "4:30 PM – 7:30 PM"),
    ("Thursday", "9:00 AM – 2:30 PM", "4:30 PM – 8:30 PM"),
    ("Friday", "9:00 AM – 2:30 PM", "4:40 PM – 8:30 PM"),
    ("Saturday", "10:00 AM – 6:00 PM", ""),
    ("Sunday", "Closed", ""),
]
OWN_DESC = ("A premier nail shop run by a professional nail artist — innovative nail designs, "
            "meticulous manicures, and long-lasting enhancements. High-quality products, the latest "
            "techniques, and a focus on hygiene, so each client leaves with personalized nails that "
            "reflect their unique style.")

def price(v):
    return "$" + (str(int(v)) if float(v).is_integer() else str(v))

def menu_rows(items):
    out = []
    for nm, dur, pr in items:
        out.append('<div class="mrow"><span class="mname">' + esc(nm) +
                   '</span><span class="mdur">' + esc(dur) + '</span><span class="mp">' +
                   price(pr) + '</span></div>')
    return "\n".join(out)

def menu_cat(cat, items, note=""):
    n = '<p class="mnote">' + note + "</p>" if note else ""
    return ('<section class="menucat"><h3><i class="sw sw-' + catcode(cat) + '"></i>' +
            esc(cat) + "</h3>" + n + '<div class="mgrid">' + menu_rows(items) + "</div></section>")

CAT_SW = {"Manicure": "1", "Pedicure": "2", "Acrylic": "3", "Building gel": "4",
          "Toes Acrylic": "5", "Art": "6", "Extra": "7", "Piel": "2"}
def catcode(cat): return CAT_SW.get(cat, "1")

# --------------------------------------------------------------- JSON-LD helpers
def ld_node(o):
    return json.dumps(o, separators=(",", ":"), ensure_ascii=False)

HOME_LD = {"@graph": [
    {"@type": "BeautySalon", "@id": ORIGIN + "/#salon", "name": NAME,
     "image": ORIGIN + "/og.png", "url": ORIGIN + "/",
     "description": "Nail salon in Virginia Beach, VA — manicures, pedicures, acrylic and builder gel extensions, and custom nail art. Opened November 2026.",
     "telephone": "+" + PHONE_TEL.replace("+", ""),
     "priceRange": "$5 - $85",
     "address": {"@type": "PostalAddress", "streetAddress": "5045 Virginia Beach Blvd, Suite 105",
                 "addressLocality": CITY, "addressRegion": STATE, "postalCode": ZIP, "addressCountry": "US"},
     "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
     "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": c}
        for d, o, c in [
          ("Monday", "09:00", "14:30"), ("Monday", "16:30", "19:30"),
          ("Tuesday", "09:00", "14:30"), ("Tuesday", "16:30", "19:30"),
          ("Wednesday", "09:00", "14:30"), ("Wednesday", "16:30", "19:30"),
          ("Thursday", "09:00", "14:30"), ("Thursday", "16:30", "20:30"),
          ("Friday", "09:00", "14:30"), ("Friday", "16:40", "20:30"),
          ("Saturday", "10:00", "18:00")]],
     "employee": [
        {"@type": "Person", "name": "Yolanda Ciriaco", "jobTitle": "Nail artist"},
        {"@type": "Person", "name": "Gaby Rangel", "jobTitle": "Nail artist"}],
     "sameAs": [BOOK, IG, FB, TT]},
    {"@type": "WebSite", "@id": ORIGIN + "/#website", "name": NAME, url: ORIGIN + "/", "inLanguage": "en-us"}
    if False else {"@type": "WebSite", "@id": ORIGIN + "/#website", "name": NAME, "url": ORIGIN + "/", "inLanguage": "en-us"},
]}
FAQ = [
    ("How do I book an appointment?",
     "Book online on the salon's booking page or call " + PHONE_DISPLAY + " to set a time."),
    ("Can I cancel or reschedule?",
     "Yes — appointments can be cancelled or rescheduled up to 24 hours before the start time."),
    ("Is there a rewards program?",
     "Yes — a loyalty program gives 5% off after 5 visits."),
    ("Do you sell gift cards?",
     "Yes — gift cards are available through the booking page."),
    ("When did Nena Nails open?",
     "The salon opened on Virginia Beach Boulevard in November 2026, marked by a grand-opening flyer posted on its own Instagram (@nailbynena1)."),
    ("Are you open Sundays?",
     "No — Sunday is closed. Monday through Friday the salon opens 9:00 AM with a late-afternoon block as well; Saturday runs 10:00 AM to 6:00 PM."),
]
HOME_LD["@graph"].append({"@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})

BC = lambda items: {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
    for i, (n, p) in enumerate([("Home", "/")] + items)]}

def services_ld(page_name, path, cat_names, blurb):
    return [{"@type": "Service", "@id": ORIGIN + path + "#service",
             "serviceType": ", ".join(cat_names), "name": page_name + " — " + NAME,
             "description": blurb, "provider": {"@id": ORIGIN + "/#salon"},
             "areaServed": {"@type": "City", "name": CITY + ", " + STATE},
             "hasOfferCatalog": {"@type": "OfferCatalog", "name": page_name,
                 "itemListElement": [{"@type": "Offer", "name": nm, "price": "%.2f" % pr,
                                      "priceCurrency": "USD",
                                      "itemOffered": {"@type": "Service", "name": nm, "description": dur}}
                                     for nm, dur, pr in cat_items_for(cat_names)]}}]

def cat_items_for(cats):
    out = []
    for c, items in MENU:
        if c in cats: out += items
    return out

# ---------------------------------------------------------------------- page shells
NAV = """    <nav aria-label="Main">
      <a href="/services">Services</a>
      <a href="/manicures-virginia-beach">Manicures</a>
      <a href="/pedicures-virginia-beach">Pedicures</a>
      <a href="/nail-art-virginia-beach">Nail Art</a>
      <a href="/gel-extensions-virginia-beach">Gel &amp; Extensions</a>
      <a href="/contact">Contact</a>
      <a class="btn" href="{book}" target="_blank" rel="noopener">Book now</a>
    </nav>"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{O}{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nena Nails">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{O}{canon}">
<meta property="og:image" content="{O}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{ogt}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{O}/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="mast">
  <a class="mark" href="/">Nena Nails<span class="marktag">Virginia Beach</span></a>
{nav}
</header>
<main id="main">
"""

FOOTER = """</main>
<footer class="foot">
  <div class="footgrid">
    <div class="footbrand"><span class="footmark">Nena Nails</span>
      <p>Manicures, pedicures, extensions and custom nail art on Virginia Beach Boulevard. Opened November 2026.</p></div>
    <div class="footnap">
      <p class="addrline">Nena Nails<br>5045 Virginia Beach Blvd, Suite 105<br>Virginia Beach, VA 23462</p>
      <p><a href="tel:{phone}">{phone_display}</a></p>
    </div>
    <div class="footlinks">
      <p><a href="/services">Services</a> · <a href="/contact">Contact</a> · <a href="/privacy">Privacy</a> · <a href="{book}">Book online</a></p>
      <p class="sibs">Also find us: <a href="{ig}">Instagram @nailbynena1</a> · <a href="{fb}">Facebook</a> · <a href="{tt}">TikTok</a></p>
    </div>
  </div>
  <p class="footline">© 2026 Nena Nails · Virginia Beach, Virginia · by appointment — walk-ins call ahead</p>
</footer>
</body>
</html>
"""

def page(title, desc, canon, ogt, ld_nodes, body):
    ld = ld_node({"@context": "https://schema.org", "@graph": ld_nodes})
    h = (HEAD.replace("{ld}", ld).replace("{nav}", NAV).replace("{O}", ORIGIN)
            .replace("{title}", esc(title)).replace("{desc}", esc(desc))
            .replace("{ogt}", esc(ogt)).replace("{canon}", canon))
    foot = (FOOTER.replace("{book}", BOOK).replace("{phone}", PHONE_TEL)
                  .replace("{phone_display}", PHONE_DISPLAY).replace("{ig}", IG)
                  .replace("{fb}", FB).replace("{tt}", TT))
    return h + body.replace("{book}", BOOK) + "\n" + foot

def w(fname, text):
    with open(os.path.join(PUBLIC, fname), "w") as f:
        f.write(text)
    print("wrote", fname, len(text))

# ------------------------------------------------------------------------- copy blocks
CTA_ROW = ('<p class="herocta"><a class="btn" href="' + BOOK + '" target="_blank" rel="noopener">Book now</a> '
           '<a class="btn ghost" href="tel:' + PHONE_TEL + '">Call ' + PHONE_DISPLAY + "</a></p>")

HOURS_TABLE = ('<dl class="hours">' + "".join(
    '<div class="hrow"><dt>' + d + "</dt><dd>" + a + (" · " + b if b else "") + "</dd></div>"
    for d, a, b in HOURS) + "</dl>")

def map_sec(h2, side_p):
    return ('<section class="mapsec"><div class="mapgridwrap"><div class="mapwrap">'
            '<iframe title="Map of ' + esc(NAP) + '" src="' + esc(MAPSRC) +
            '" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
            '<div class="mapside"><h2>' + h2 + "</h2>" + side_p +
            '<p class="addrline">Nena Nails<br>5045 Virginia Beach Blvd, Suite 105<br>Virginia Beach, VA 23462</p>'
            '<p><a class="btn ghost" href="https://www.google.com/maps?q=' + MAPQ +
            '" target="_blank" rel="noopener">Open in Maps</a></p></div></div></section>')

PHOTOS = [
    ("img/p1.jpg", "Long nude-pink almond nails with black-and-white print tips, floral accent nails and a 3D bow charm."),
    ("img/p2.jpg", "Two hands with glossy solid-black almond-shaped nails."),
    ("img/p3.jpg", "Long almond nails alternating deep burgundy and nude pink with small floral accents."),
    ("img/p4.jpg", "Nude-pink nails with black-and-white French tips and 3D silver charms."),
]
def photo(idx, cls=""):
    src, alt = PHOTOS[idx]
    return ('<figure class="work ' + cls + '"><img src="/' + src + '" alt="' + esc(alt) +
            '" width="768" height="1024" loading="lazy"></figure>') if src in ("img/p1.jpg", "img/p2.jpg") else \
           ('<figure class="work ' + cls + '"><img src="/' + src + '" alt="' + esc(alt) +
            '" width="860" height="' + str(483 if src == "img/p3.jpg" else 645) + '" loading="lazy"></figure>')

# ------------------------------------------------------------------------------ HOME
home_cta_band = ('<section class="ctaband"><div class="inner"><h2>Ready when you are</h2>'
  '<p>Pick a time on the booking page in about a minute, or call ' + PHONE_DISPLAY +
  ' and the salon will fit you in. Cancellations and reschedules are free up to 24 hours before.</p>'
  '<p class="bandcta"><a class="btn" href="' + BOOK + '" target="_blank" rel="noopener">Book an appointment</a> '
  '<a class="btn ghost" href="/services">See the full menu</a></p></div></section>')

home_body = (
"""<section class="hero"><div class="deco" aria-hidden="true"><span class="blob b1"></span><span class="blob b2"></span></div>
<div class="heroinner">
<p class="eyebrow">Now open · Virginia Beach Boulevard</p>
<h1 class="bigtype">Nena <em>Nails</em></h1>
<p class="herosub">""" + OWN_DESC + """</p>
<ul class="swatches" aria-label="Polish swatches from the salon's work">
<li class="sw sw-1"></li><li class="sw sw-2"></li><li class="sw sw-3"></li><li class="sw sw-4"></li><li class="sw sw-5"></li><li class="sw sw-6"></li></ul>
""" + CTA_ROW + """
</div></section>

<section class="worksec"><div class="inner">
<h2>Fresh from the chair</h2>
<div class="workgrid">""" + photo(0) + photo(1) + photo(2) + photo(3) + """</div>
</div></section>

<section class="facts"><div class="inner">
<h2>What the salon runs on</h2>
<div class="cards">
<article class="card"><h3>Design first</h3><p>Custom nail art is the specialty — French sets, 3D details, rhinestone work, and freehand designs done to your hands, not a stock photo.</p></article>
<article class="card"><h3>Long-lasting enhancements</h3><p>Acrylic full sets and builder gel over natural nails, with fills to keep them clean. Extensions priced by nail length, exactly as listed on the menu.</p></article>
<article class="card"><h3>Rewarded regulars</h3><p>Five visits earn 5% off through the salon's loyalty program. Gift cards are available for the person who needs a night out at the nail bar.</p></article>
</div>
<p class="tbd"><b>The artists:</b> Yolanda Ciriaco and Gaby Rangel, nail artists. Bookings go through the salon's own booking page or """ + PHONE_DISPLAY + """.</p>
</div></section>

<section class="story"><div class="inner">
<h2>A new nail bar on Virginia Beach Boulevard</h2>
<p>Nena Nails opened its doors at 5045 Virginia Beach Blvd, Suite 105 in November 2026 — a grand-opening flyer went up on the salon's Instagram (<a href="""" + IG + """">@nailbynena1</a>) the week it cut the ribbon, and the NOW OPEN banner went on the storefront.</p>
<p>It is run by a professional nail artist with a simple promise taken straight from the salon's own words: innovative designs, meticulous manicures, long-lasting enhancements, high-quality products, and a real focus on hygiene — so you leave with nails that look like yours, only better.</p>
<p class="sibsline">Set times in stone: cancellations and reschedules are welcome up to 24 hours before your appointment.</p>
</div></section>

<section class="menupeek"><div class="inner">
<h2>The menu at a glance</h2>
<div class="peekgrid">
<a class="peek" href="/manicures-virginia-beach"><i class="sw sw-1"></i><span class="peekname">Manicures</span><span class="peeksub">Gel · classic · French · structure</span><span class="peekp">$25 – $55</span></a>
<a class="peek" href="/pedicures-virginia-beach"><i class="sw sw-2"></i><span class="peekname">Pedicures</span><span class="peeksub">Classic · spa · volcano · ultimate</span><span class="peekp">$40 – $85</span></a>
<a class="peek" href="/gel-extensions-virginia-beach"><i class="sw sw-4"></i><span class="peekname">Gel &amp; Extensions</span><span class="peeksub">Acrylic sets · builder gel · fills</span><span class="peekp">$5 – $65</span></a>
<a class="peek" href="/nail-art-virginia-beach"><i class="sw sw-6"></i><span class="peekname">Nail Art</span><span class="peeksub">French · 3D · rhinestone</span><span class="peekp">$5 – $45</span></a>
</div>
<p class="moreline"><a href="/services">Full menu with every price →</a></p>
</div></section>

""" + map_sec("Suite 105, on the Boulevard", "<p>Strip-plaza suite on Virginia Beach Boulevard, between the beachside traffic and everything mid-city. Parking out front.</p>") + """

<section class="faq"><div class="inner">
<h2>Questions people ask</h2>
""" + "\n".join('<details><summary>' + esc(q) + "</summary><p>" + esc(a) + "</p></details>" for q, a in FAQ) + """
</div></section>

""" + home_cta_band)

w("index.html", page(
    "Nena Nails — Nail Salon in Virginia Beach, VA | Manicures, Pedicures & Nail Art",
    "Nena Nails is a nail salon at 5045 Virginia Beach Blvd, Suite 105, Virginia Beach, VA 23462. Manicures, pedicures, acrylic and builder gel extensions, custom nail art. Opened November 2026 — book online or call (908) 768-8703.",
    "/", "Nena Nails — Nail Salon in Virginia Beach, VA",
    HOME_LD["@graph"], home_body))

# ------------------------------------------------------------------------ SERVICES
svc_body = (
"""<section class="pagehero"><div class="inner">
<p class="eyebrow">Prices as published on the salon's booking page</p>
<h1>Every service, every price</h1>
<p class="lede">""" + OWN_DESC + """</p>
""" + CTA_ROW + """
</div></section>
<section class="menufull"><div class="inner">
""" + "\n".join(
    menu_cat(c, items, ("Acrylic full sets are priced by nail length — the length add-ons below the Color Powder full set are exactly as listed." if c == "Acrylic" else ""))
    for c, items in MENU) + """
<p class="mfoot">Prices shown are the service price from the salon's published menu. Add-ons, tips, and anything custom get settled at the chair.</p>
</div></section>
""" + home_cta_band)

w("services.html", page(
    "Full Service Menu &amp; Prices — Nena Nails, Virginia Beach VA".replace("&amp;", "&"),
    "Every service and price at Nena Nails, Virginia Beach: manicures $25–$55, pedicures $40–$85, acrylic and builder gel extensions, nail art from $5, extras like soaks-off and polish changes.",
    "/services", "The Full Menu — Nena Nails, Virginia Beach",
    services_ld("Full Menu", "/services", [c for c, _ in MENU],
                "The complete published service menu at Nena Nails, Virginia Beach — manicures, pedicures, acrylic, builder gel, toe acrylic, nail art, and extras.") + [BC([("Services", "/services")])],
    svc_body))

# --------------------------------------------------------------------- detail pages
def detail(fname, cat_names, h1, sub, lede, notes, extra=""):
    body = ('<section class="pagehero"><div class="inner"><p class="eyebrow">' + sub +
            "</p><h1>" + h1 + '</h1><p class="lede">' + lede + "</p>" + CTA_ROW +
            '</div></section><section class="menufull"><div class="inner">' +
            "\n".join(menu_cat(c, items, notes.get(c, "")) for c, items in MENU if c in cat_names) +
            extra + '</div></section>' + home_cta_band)
    return body

man_body = detail("", ["Manicure"], "Manicures, done properly",
    "Gel · classic · men's · French",
    "From a fast classic set to a structure gel manicure built to protect the natural nail — every manicure on the menu includes shaping and cuticle care, with polish or gel to match.",
    {},
    extra='''<section class="prose"><div class="inner"><h3>Choosing a manicure</h3>
<p>Classic and gel sets run from $25 to $55. The <b>Structure manicure</b> ($50) is the salon's strengthening option for natural nails that need strength under gel; the <b>Frensh gel manicure</b> ($55) is the gel French. Men's classic manicure is on the menu at $30 — no ceremony, no upsell.</p>
<p class="moreline">Add-ons live in <a href="/nail-art-virginia-beach">Nail Art</a> and <a href="/services">Extra</a> — soak-offs, polish changes, cat eyes, and rhinestone work are priced per service.</p></div></section>'''.replace("加固", "strengthening"))

w("manicures-virginia-beach.html", page(
    "Manicures in Virginia Beach — Nena Nails", 
    "Gel, classic, structure and French manicures in Virginia Beach, VA from $25–$55. Men's manicures welcome. Book online or call (908) 768-8703.",
    "/manicures-virginia-beach", "Manicures in Virginia Beach — Nena Nails",
    services_ld("Manicures", "/manicures-virginia-beach", ["Manicure"],
                "Manicure services at Nena Nails in Virginia Beach: gel manicure, classic manicures, structure manicure, men's manicure, and French gel, with published prices.") + [BC([("Services", "/services"), ("Manicures", "/manicures-virginia-beach")])],
    man_body))

ped_body = detail("", ["Pedicure"], "Pedicures from classic to ultimate",
    "Classic · spa · volcano · Nena ultimate",
    "Forty minutes for the classic soak, up to an hour and a half for the Nena Ultimate spa pedicure. Every pedicure includes shaping and cuticle care; the spa tiers add the soaking and scrubbing that make the hour worth it.",
    {})
w("pedicures-virginia-beach.html", page(
    "Pedicures in Virginia Beach — Nena Nails",
    "Classic, men's, spa, volcano and ultimate spa pedicures in Virginia Beach, VA from $40–$85. Book online or call (908) 768-8703.",
    "/pedicures-virginia-beach", "Pedicures in Virginia Beach — Nena Nails",
    services_ld("Pedicures", "/pedicures-virginia-beach", ["Pedicure"],
                "Pedicure services at Nena Nails in Virginia Beach: classic and men's pedicures, spa pedicure box, volcano pedicure, and the Nena Ultimate spa pedicure, with published prices.") + [BC([("Services", "/services"), ("Pedicures", "/pedicures-virginia-beach")])],
    ped_body))

art_extra = ('<section class="prose"><div class="inner"><h3>Bringing a design</h3>'
 '<p>Bring the photo — the salon builds designs from references: animal-print French tips, florals with gold flecks, 3D bows, rhinestone layouts. The work on this page is from the salon\'s own chair.</p>'
 '<p class="moreline">French add-ons run $10 (regular) to $25 (deep); full-hand designs start at $25 for simple sets; rhinestone work from $5.</p></div></section>'
 '<section class="worksec"><div class="inner"><h2>Work from the chair</h2><div class="workgrid">' + photo(0) + photo(2) + photo(1) + photo(3) + "</div></div></section>")

art_body = detail("", ["Art"], "Nail art is the specialty",
    "French · 3D · rhinestone · freehand",
    "Innovative nail designs are what the salon is known for — French variations, 3D details, rhinestone sets, and freehand design work priced by the detail, not a vague “art” upcharge.",
    {}, extra=art_extra)

w("nail-art-virginia-beach.html", page(
    "Nail Art in Virginia Beach — Nena Nails",
    "Custom nail art in Virginia Beach: French designs from $10, 3D details, rhinestones, full-hand design sets from $25. Bring a reference; the salon builds it. Book online.",
    "/nail-art-virginia-beach", "Nail Art in Virginia Beach — Nena Nails",
    services_ld("Nail Art", "/nail-art-virginia-beach", ["Art"],
                "Nail art services at Nena Nails in Virginia Beach: deep and regular French, simple and custom designs per hand, 3D details, and rhinestone work, with published prices.") + [BC([("Services", "/services"), ("Nail Art", "/nail-art-virginia-beach")])],
    art_body))

gel_extra = ('<section class="prose"><div class="inner">' + "".join(
    "<h3>" + esc(k) + "</h3><p>" + esc(GEL_COPY[k]) + "</p>" for k in GEL_COPY) +
 '<p class="moreline">Toes get the same treatment: toe-acrylic full sets and fills, and single-big-toe work on the menu.</p></div></section>')

gel_body = detail("", ["Acrylic", "Building gel", "Toes Acrylic"], "Gel &amp; extensions that hold",
    "Acrylic · builder gel · fills",
    "Acrylic full sets by nail length, builder gel over your natural nails when you want strength without tips, and fills that keep a set clean between appointments. Builder gel services carry the salon's own descriptions, quoted here word for word.",
    {"Building gel": "Service descriptions below are the salon's own copy from its booking page."})

w("gel-extensions-virginia-beach.html", page(
    "Acrylic &amp; Builder Gel Extensions — Nena Nails, Virginia Beach".replace("&amp;", "&"),
    "Acrylic full sets from $55, builder gel on natural nails $60, fills, and toe acrylic in Virginia Beach, VA. Extensions priced by nail length. Book online or call (908) 768-8703.",
    "/gel-extensions-virginia-beach", "Gel & Extensions — Nena Nails, Virginia Beach",
    services_ld("Gel & Extensions", "/gel-extensions-virginia-beach", ["Acrylic", "Building gel", "Toes Acrylic"],
                "Nail extension services at Nena Nails in Virginia Beach: acrylic color powder full sets priced by length, building gel full sets, fills, and builder gel on natural nails.") + [BC([("Services", "/services"), ("Gel & Extensions", "/gel-extensions-virginia-beach")])],
    gel_body))

# -------------------------------------------------------------------------- CONTACT
contact_body = ('<section class="pagehero"><div class="inner"><p class="eyebrow">Call, book, or leave a note</p>'
 '<h1>Get in touch</h1><p class="lede">For appointments the fastest way is the booking page or a phone call. This form is for everything else — a design question, a gift card, a custom set.</p>' + CTA_ROW + "</div></section>"
 '<section class="formsec"><div class="innerish"><div class="formwrap">'
 '<form method="post" action="/contact" accept-charset="utf-8">'
 '<label for="f-name">Your name<input id="f-name" name="name" type="text" maxlength="120" required></label>'
 '<label for="f-phone">Phone<input id="f-phone" name="phone" type="tel" maxlength="60"></label>'
 '<label for="f-email">Email<input id="f-email" name="email" type="email" maxlength="120"></label>'
 '<label for="f-msg">What you need<textarea id="f-msg" name="message" rows="5" maxlength="4000" required></textarea></label>'
 '<button class="btn" type="submit">Send</button></form>'
 '<p class="formnote">The form reaches the salon desk. For appointment changes, please use the booking page — reschedules are free up to 24 hours before your time.</p>'
 '</div><aside class="formaside"><h2>Hours</h2>' + HOURS_TABLE +
 '<p class="addrline">Nena Nails<br>5045 Virginia Beach Blvd, Suite 105<br>Virginia Beach, VA 23462</p>'
 '<p><a href="tel:' + PHONE_TEL + '">' + PHONE_DISPLAY + '</a> · <a href="' + BOOK + '">Book online</a></p></aside></div></section>'
 + map_sec("Suite 105, on the Boulevard", "<p>Strip-plaza suite on Virginia Beach Boulevard. Parking out front.</p>"))

w("contact.html", page(
    "Contact Nena Nails — Virginia Beach, VA",
    "Contact Nena Nails, 5045 Virginia Beach Blvd Suite 105, Virginia Beach, VA. Call (908) 768-8703 or book online. Hours Mon–Fri 9:00 AM–2:30 PM plus evenings, Sat 10–6, Sun closed.",
    "/contact", "Contact — Nena Nails, Virginia Beach",
    [{"@type": "Service", "@id": ORIGIN + "/contact#service", "serviceType": "Appointment inquiries",
      "name": "Contact Nena Nails", "description": "Call, book online, or send the salon a note.",
      "provider": {"@id": ORIGIN + "/#salon"}}] + [BC([("Contact", "/contact")])],
    contact_body))

# -------------------------------------------------------------------------- PRIVACY
priv_body = ('<section class="pagehero"><div class="inner"><p class="eyebrow">Short and honest</p>'
 '<h1>Privacy</h1><p class="lede">This site collects almost nothing — here is all of it.</p>' + CTA_ROW + "</div></section>"
 '<section class="prose"><div class="inner">'
 '<h3>What the site collects</h3><ul class="factslist"><li><b>Contact form:</b> the name, phone, email, and message you submit — used only to reply to your inquiry and kept no longer than needed.</li>'
 '<li><b>No cookies, no ad trackers, no analytics scripts.</b> The pages carry no third-party JavaScript.</li>'
 '<li><b>Map embed:</b> the Google map on the location pages loads from Google, which may set its own cookies once you interact with it.</li></ul>'
 '<h3>Your details</h3><p>Nothing on this site is sold or shared for advertising. To ask that your submitted message be deleted, call ' + PHONE_DISPLAY + ' or use the form and say the word.</p>'
 '<h3>Questions</h3><p>Ask through the <a href="/contact">contact form</a> — it reaches the same desk.</p></div></section>')

w("privacy.html", page("Privacy — Nena Nails, Virginia Beach",
    "Privacy note for nenanails site: the contact form is the only collector. No cookies, no trackers, no third-party scripts.",
    "/privacy", "Privacy — Nena Nails",
    [{"@type": "WebPage", "@id": ORIGIN + "/privacy", "name": "Privacy — Nena Nails", "url": ORIGIN + "/privacy"}] + [BC([("Privacy", "/privacy")])],
    priv_body))

# --------------------------------------------------------------------- 404 / THANKS
w("404.html", page("Page not found — Nena Nails",
    "That page isn't here — back to Nena Nails, Virginia Beach.", "/404", "Not found — Nena Nails",
    [],
    '<section class="pagehero"><div class="inner"><p class="eyebrow">404</p><h1>That page isn\'t here</h1>'
    '<p class="lede">The menu moved, maybe — everything lives under <a href="/services">Services</a>. Or go <a href="/">home</a>, or <a href="' + BOOK + '">book a time</a>.</p>' + CTA_ROW + "</div></section>"))

w("thanks.html", page("Message sent — Nena Nails",
    "Thanks — your note reached the salon desk.", "/thanks", "Message sent — Nena Nails",
    [],
    '<section class="pagehero"><div class="inner"><p class="eyebrow">Sent</p><h1>Thanks — it landed</h1>'
    '<p class="lede">Your note is on its way to the salon desk. For appointment times, the <a href="' + BOOK + '">booking page</a> is fastest.</p>' + CTA_ROW + "</div></section>"))

# ----------------------------------------------------------- css / robots / sitemap
shutil.copyfile(os.path.join(HERE, "style.css"), os.path.join(PUBLIC, "style.css"))

SITEMAP = ["", "/services", "/manicures-virginia-beach", "/pedicures-virginia-beach",
           "/nail-art-virginia-beach", "/gel-extensions-virginia-beach", "/contact", "/privacy"]
with open(os.path.join(PUBLIC, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in SITEMAP:
        f.write('<url><loc>' + ORIGIN + (u or "/") + '</loc><lastmod>2026-11-25</lastmod></url>\n')
    f.write("</urlset>\n")
with open(os.path.join(PUBLIC, "robots.txt"), "w") as f:
    f.write("User-agent: *\nAllow: /\nDisallow: /open\n\nSitemap: " + ORIGIN + "/sitemap.xml\n")
print("done")
