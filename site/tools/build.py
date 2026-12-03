#!/usr/bin/env python3
"""Regenerates index.html from the product list below.
Edit names, prices, descriptions here, then run:  python3 tools/build.py
(Static HTML is generated so Google can read every product.)"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
WHATSAPP = "263718831147"
PHONE_DISPLAY = "+263 71 883 1147"
SITE_URL = "https://streamline-wevibed.pages.dev"

CATEGORIES = [
    ("coffee", "Coffee Tables", "coffee-tiered-walnut"),
    ("tv", "TV Units & Stands", "tv-led-slatted-wall"),
    ("marble", "Marble TV Units", "marble-grand-feature"),
    ("sofas", "Sofas & Couches", "sofa-sculpted-curve"),
    ("bedroom", "Bedroom Suites", "bed-velvet-channel"),
    ("wardrobes", "Wardrobes", "wardrobe-walk-in"),
    ("storage", "Shoe Racks & Storage", "rack-illuminated"),
    ("kitchens", "Fitted Kitchens", "kitchen-two-tone-l"),
]

# (file, category, name, price USD, description)
P = [
    ("coffee-tiered-walnut", "coffee", "Tiered Walnut Coffee Table", 280, "Two-level walnut-tone table with a generous lower shelf for books and decor."),
    ("coffee-round-walnut", "coffee", "Round Walnut Tray Table", 220, "A round centrepiece in warm walnut with a lower shelf, ideal for a styled living room."),
    ("coffee-twist-base", "coffee", "Twist-Base Coffee Table", 250, "A sculptural crossed base carrying a clean timber top. Statement shape, calm finish."),
    ("coffee-oak-storage", "coffee", "Oak & White Storage Coffee Table", 320, "Oak top over a white open-storage frame. Practical space for throws and magazines."),
    ("tv-white-grey-console", "tv", "White & Grey Media Console", 980, "Low white console with soft-grey door fronts and open shelving for your devices."),
    ("tv-low-console", "tv", "Low Drawer Media Console", 1080, "Long, low unit with deep drawers and a clean top. Quiet storage under the screen."),
    ("tv-floating-shelf", "tv", "Floating Media Shelf", 1150, "A wall-mounted white unit that frees the floor and keeps the room feeling light."),
    ("tv-led-slatted-wall", "tv", "LED Slatted Entertainment Wall", 1200, "Full feature wall with timber-look slats, display niches and warm LED underglow."),
    ("marble-grand-feature", "marble", "Grand Marble Feature Wall", 1600, "A floor-to-ceiling marble-look backdrop with a long timber and white base unit."),
    ("marble-floating-panel", "marble", "Floating Marble Panel Unit", 1380, "Marble-look panel framed by timber slats, with a floating white base."),
    ("marble-fluted-panel", "marble", "Fluted Panel Floating Unit", 1300, "Soft grey fluted panelling around a marble-look screen wall and floating console."),
    ("marble-timber-slat", "marble", "Marble & Timber Slat Unit", 1520, "Warm timber slats frame a bold marble panel above a slim floating cabinet."),
    ("sofa-sculpted-curve", "sofas", "Sculpted Curve Sofa", 780, "A sculpted, curved sofa in textured cream with rust accent cushions."),
    ("sofa-blue-l-shape", "sofas", "Deep Blue L-Shaped Couch", 650, "Generous corner couch in a rich blue fabric. Deep seats built for family evenings."),
    ("bed-linen-panel", "bedroom", "Linen Panel Bedroom Suite", 900, "Upholstered bed with matching bedsides, set against a timber-slat feature wall."),
    ("bed-velvet-channel", "bedroom", "Velvet Channel Bedroom Suite", 1050, "Floor-to-ceiling channel-tufted headboard in a soft taupe with built-in lighting."),
    ("bed-tufted-headboard", "bedroom", "Tufted Headboard Suite", 1150, "Button-tufted headboard flanked by timber slats and warm wall lights."),
    ("wardrobe-walk-in", "wardrobes", "Walk-In White Wardrobe", 780, "Open white wardrobe with hanging rails, shelving and clean internal lines."),
    ("wardrobe-open-shelf", "wardrobes", "Open-Shelf Wardrobe", 920, "Cube shelving and hanging space in a matte white finish, made to your wall."),
    ("wardrobe-full-wall", "wardrobes", "Full-Wall Wardrobe", 1100, "Wall-to-wall wardrobe with drawers, rails and shelves. Storage planned to the centimetre."),
    ("rack-zigzag", "storage", "Zigzag Shoe Rack", 120, "A staggered white rack that shows off your shoes and fits tight entryways."),
    ("rack-illuminated", "storage", "Illuminated Shoe Display", 160, "Floor-to-ceiling display unit with LED lighting for shoes, bags and collectables."),
    ("rack-grey-cabinet", "storage", "Grey Display Cabinet", 190, "Tall grey cabinet mixing open cubbies with a lower closed cupboard."),
    ("kitchen-matte-cream", "kitchens", "Matte Cream Kitchen", 1800, "Handleless matte cream cabinets with black worktops and track lighting."),
    ("kitchen-two-tone-l", "kitchens", "Two-Tone L-Shaped Kitchen", 2200, "L-shaped layout in cream and charcoal with an integrated oven and timber worktop."),
    ("kitchen-marble-splash", "kitchens", "Marble Splash Kitchen", 2600, "Marble-look splashback, under-cabinet lighting and a deep black sink."),
    ("kitchen-timber-stone", "kitchens", "Timber & Stone Kitchen", 2900, "Timber wall units against a stone-effect surface. A warm, high-end finish."),
]
# fix filename typo-safe: rack-grey-cabinet image is exported as rack-grey-cabinet.webp
cat_name = {c[0]: c[1] for c in CATEGORIES}
products = []
for i, (f, c, n, pr, d) in enumerate(P):
    products.append({"id": i, "file": f, "cat": c, "catName": cat_name[c], "name": n, "price": pr, "desc": d})

e = html.escape


def card(p):
    wa = ""
    return f'''<article class="card reveal" data-id="{p["id"]}" data-cat="{p["cat"]}" data-search="{e((p["name"] + " " + p["catName"] + " " + p["desc"]).lower())}">
  <button class="card-media" type="button" data-open="{p["id"]}" aria-label="View {e(p["name"])}">
    <img src="assets/img/{p["file"]}.webp" alt="{e(p["name"])}. {e(p["catName"])} by Choose Comfort" width="1000" height="1250" loading="lazy" decoding="async">
    <span class="card-view">View details</span>
  </button>
  <div class="card-body">
    <p class="card-cat">{e(p["catName"])}</p>
    <h3 class="card-name">{e(p["name"])}</h3>
    <div class="card-foot"><p class="price"><span>From</span> ${p["price"]:,}</p>
    <a class="btn-mini" href="{{WA_{p["id"]}}}" target="_blank" rel="noopener">Enquire</a></div>
  </div>
</article>'''


def wa_link(name, cat):
    from urllib.parse import quote
    msg = f"Hi Choose Comfort, I'm interested in the {name} ({cat}). Could you share the final price and options?"
    return f"https://wa.me/{WHATSAPP}?text={quote(msg)}"


cards = "\n".join(card(p) for p in products)
for p in products:
    cards = cards.replace("{WA_%d}" % p["id"], wa_link(p["name"], p["catName"]).replace("&", "&amp;"))

chips = '<button class="chip is-on" type="button" data-filter="all" aria-pressed="true">All <small>%d</small></button>' % len(products)
chips += "".join(
    f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false">{e(n)} <small>{sum(1 for p in products if p["cat"] == k)}</small></button>'
    for k, n, _ in CATEGORIES)

tiles = "".join(
    f'''<a class="tile reveal" href="#collection" data-go="{k}">
  <img src="assets/img/{img}.webp" alt="" width="1000" height="1250" loading="lazy" decoding="async">
  <span class="tile-name">{e(n)}</span><span class="tile-count">{sum(1 for p in products if p["cat"] == k)} designs</span></a>'''
    for k, n, img in CATEGORIES)

ld = {
    "@context": "https://schema.org",
    "@type": "FurnitureStore",
    "name": "Choose Comfort",
    "url": SITE_URL,
    "image": SITE_URL + "/assets/img/og.jpg",
    "telephone": "+" + WHATSAPP,
    "description": "Bespoke furniture and interiors in Harare, Zimbabwe: TV wall units, sofas, bedroom suites, wardrobes and fitted kitchens.",
    "address": {"@type": "PostalAddress", "addressLocality": "Harare", "addressCountry": "ZW"},
    "priceRange": "$$",
}

tpl = (ROOT / "tools" / "template.html").read_text(encoding="utf-8")
out = (tpl.replace("{{CARDS}}", cards).replace("{{CHIPS}}", chips).replace("{{TILES}}", tiles)
       .replace("{{COUNT}}", str(len(products))).replace("{{PHONE}}", PHONE_DISPLAY)
       .replace("{{WA}}", f"https://wa.me/{WHATSAPP}").replace("{{SITE_URL}}", SITE_URL)
       .replace("{{LD}}", json.dumps(ld, indent=2))
       .replace("{{DATA}}", json.dumps({"whatsapp": WHATSAPP, "products": products}, ensure_ascii=False).replace("</", "<\\/")))
(ROOT / "index.html").write_text(out, encoding="utf-8")
print("built index.html with", len(products), "products")
