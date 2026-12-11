#!/usr/bin/env python3
"""Writes the site pages from Lola's website copy. Edit this file, then run: python3 build.py"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent

# The HoneyBook inquiry form (from Lola's website doc).
HONEYBOOK_URL = "https://www.honeybook.com/widget/lola_lux_experience_llc_191881/cf_id/60db9cbbea2d043cbace2011"
# HoneyBook's own embed for the same contact form: its script puts the form in a frame on the page and sizes it.
# (The widget link above can't be framed directly: HoneyBook blocks that.)
HONEYBOOK_PLACEMENT = "60db9cbbae00a30007f2b749"
HONEYBOOK_EMBED = (f'<div class="hb-p-{HONEYBOOK_PLACEMENT}-1"></div>'
                   '<script>(function(h,b,s,n,i,p,e,t){h._HB_=h._HB_||{};h._HB_.pid=i;t=b.createElement(s);t.type="text/javascript";'
                   't.async=!0;t.src=n;e=b.getElementsByTagName(s)[0];e.parentNode.insertBefore(t,e);})(window,document,"script",'
                   '"https://widget.honeybook.com/assets_users_production/websiteplacements/placement-controller.min.js",'
                   f'"{HONEYBOOK_PLACEMENT}");</script>')

# ---------- Launch settings: fill these in, then run python3 build.py ----------
# The live address, with https:// and no slash at the end, e.g. "https://www.lolaluxexperience.com".
# Turns on canonical links, full addresses for link previews, the business details' links and sitemap.xml.
SITE_URL = ""
# Contact details for the footer and for Google. Leave empty to leave them out.
EMAIL = ""
PHONE = ""  # e.g. "+1 202 555 0100"
INSTAGRAM_URL = "https://www.instagram.com/llxexperience/"
# Lola's TikTok profile, e.g. "https://www.tiktok.com/@handle". The TikTok icon is hidden while this is empty.
TIKTOK_URL = ""
# Where Lola works: used in the business details Google reads.
AREA_SERVED = ["Washington, DC", "Maryland", "Virginia"]

IG_ICON = '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg>'
TIKTOK_ICON = '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="1.084 -0.481 21.823 25.033" fill="currentColor"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg>'

# The address that receives Christmas Gift applications: api/christmas-gift.mjs, a Vercel function that emails
# the application to Lola and a confirmation to the couple through Resend (its settings are listed in that file).
RAFFLE_FORM_ENDPOINT = "/api/christmas-gift"

NAME = "Lola Lux Experience"
LEGAL = "Lola Lux Experience LLC"
ACTION = "Start your inquiry"
BRAND_ACTION = "Begin your experience"  # used once, in the home hero
# Every inquiry button goes straight to the HoneyBook form, shown on the Inquiry page.
FORM = "inquiry.html#inquire"
GIFT_ACTION = "Apply for the Christmas Gift"
GIFT_FORM = "christmas-gift.html#apply"
NAV = [("about.html", "About LLX"), ("services.html", "Services"), ("portfolio.html", "Portfolio"),
       ("inquiry.html", "Inquiry"), ("christmas-gift.html", "Christmas Gift")]

# Lola's photographs have descriptive file names (they help image search): assets/img/<name>-<width>.webp
FILES = {
 "llx-lola": "lola-adeigbe-founder-creative-director",
 "llx-first-dance": "first-dance-white-floral-arch-ballroom-wedding",
 "llx-pf01": "ivory-wedding-florals-hillside-ceremony",
 "llx-pf02": "white-ceremony-chairs-ivory-florals-hillside",
 "llx-pf03": "tiered-white-wedding-cake-styled-table",
 "llx-pf04": "tall-ivory-floral-centerpieces-reception",
 "llx-pf05": "reception-tables-ivory-florals-clear-chairs",
 "llx-pf06": "evening-lounge-draped-canopies-string-lights",
 "llx-pf07": "peach-pink-floral-arrangement-candles",
 "llx-pf08": "tropical-orange-pink-floral-centerpiece",
 "llx-pf09": "tropical-florals-sage-linens-string-lights",
 "llx-pf10": "tropical-orange-floral-arrangement-monstera",
 "llx-pf14": "white-gold-ballroom-wedding-floral-arch",
 "llx-pf16": "tall-white-floral-centerpiece-gold-table",
 "llx-pf17": "gold-beaded-charger-wedding-place-setting",
 "llx-pf18": "sweetheart-table-white-floral-arch",
 "llx-pf19": "tall-white-florals-candles-gold-reception",
 "llx-pf20": "white-floral-tree-gold-chairs-ballroom",
 "llx-pf22": "pillar-candles-white-blooms-mirrored-table",
 "llx-pf24": "white-lounge-florals-blue-lit-floral-wall",
 "llx-pf25": "dessert-table-dark-florals-crystal-chandelier",
 "llx-pf27": "white-floral-centerpieces-blue-lit-reception",
 "llx-pf28": "crystal-draped-mirrored-column-reception",
 "llx-pf29": "towering-white-floral-centerpiece-gold-stand",
 "llx-pf30": "white-florals-candles-mirrored-stands",
}

# Stand-in photographs (see assets/img/credits.json). id: (width, height, largest file, alt)
PHOTOS = {
    "table":   ("f189923665", 960, 1433, [500, 960], "Wedding table with flowers, fruit and green napkins"),
    "cake":    ("f197293152", 960, 1433, [500, 960], "Tiered wedding cake on a garden table"),
    "chairs":  ("f189655996", 500, 746, [500], "White chairs set out for a garden ceremony"),
    "altar":   ("f189656848", 960, 640, [500, 960], "Outdoor ceremony table under draped white fabric and greenery"),
    "hall":    ("f116757568", 1280, 853, [500, 960, 1280], "Reception hall set with round tables and gold chairs"),
    "terrace": ("f202314621", 1280, 853, [500, 960, 1280], "Long table with gold chairs on a sunny terrace"),
    "dessert": ("f186339135", 1280, 853, [500, 960, 1280], "Dessert table with pastries and flowers"),
    "banquet": ("f196430907", 500, 746, [500], "Banquet tables in a softly lit reception room"),
    "dining":  ("f196430913", 960, 1433, [500, 960], "Place settings and floral centerpieces on a long table"),
    "lights":  ("f196498020", 1280, 853, [500, 960, 1280], "Evening dessert table strung with small lights"),
    "hands":   ("f194443110", 1280, 908, [500, 960, 1280], "Couple holding hands at a set table"),
    "garden":  ("f189436526", 960, 1433, [500, 960], "Dessert table with flowers set up on a lawn"),
    "stage":   ("f197077388", 960, 1433, [500, 960], "Lighting truss and flowers at an outdoor stage"),
    # Lola's own photograph, from her website doc
    "lola":    ("llx-lola", 1365, 2048, [640, 960, 1365], "Lola Adeigbe in an olive gown before draped olive and burgundy velvet"),
    # Lola's portfolio, from her website doc
    "pf01": ("llx-pf01", 640, 960, [640], "Ivory floral arrangements on a hillside above a river valley"),
    "pf02": ("llx-pf02", 640, 960, [640], "White ceremony chairs among ivory floral arrangements on a hillside"),
    "pf03": ("llx-pf03", 640, 960, [640], "A tiered white cake on a styled table at night"),
    "pf04": ("llx-pf04", 640, 960, [640], "Tall ivory floral centerpieces over a set reception table"),
    "pf05": ("llx-pf05", 640, 960, [640], "Reception tables with ivory florals and clear chairs at night"),
    "pf06": ("llx-pf06", 1024, 682, [1024], "An evening lounge under draped canopies and string lights"),
    "pf07": ("llx-pf07", 640, 960, [640], "A peach and pink floral arrangement with candles on a table"),
    "pf08": ("llx-pf08", 640, 960, [640], "A tropical centerpiece of orange and pink blooms over a set table"),
    "pf09": ("llx-pf09", 640, 960, [640], "Round tables with sage linens and tropical florals under string lights"),
    "pf10": ("llx-pf10", 640, 960, [640], "A tropical arrangement of orange blooms and monstera leaves"),
    # the white-and-gold ballroom wedding
    "pf14": ("llx-pf14", 1600, 1201, [800, 1600], "A couple under a white floral arch in an ivory-draped ballroom"),
    "pf16": ("llx-pf16", 1000, 1331, [600, 1000], "A tall white floral centerpiece above a gold-set round table"),
    "pf17": ("llx-pf17", 1000, 1331, [600, 1000], "A gold beaded charger and menu card at a place setting"),
    "pf18": ("llx-pf18", 1600, 1201, [800, 1600], "A sweetheart table under a white floral arch"),
    "pf19": ("llx-pf19", 1000, 1331, [600, 1000], "Tall white florals and candles over gold reception tables"),
    "pf20": ("llx-pf20", 1000, 1331, [600, 1000], "A white floral tree over a table of gold chairs in an ivory ballroom"),
    "pf22": ("llx-pf22", 1000, 1499, [600, 1000], "Pillar candles and white blooms on a mirrored table"),
    # the evening reception
    "pf24": ("llx-pf24", 1999, 1333, [800, 1999], "A white lounge with florals before a blue-lit floral wall"),
    "pf25": ("llx-pf25", 1999, 1332, [800, 1999], "A dessert table before dark florals and a crystal chandelier"),
    "pf27": ("llx-pf27", 1999, 1333, [800, 1999], "White floral centerpieces over a reception lit in blue"),
    "pf28": ("llx-pf28", 1000, 1499, [600, 1000], "A crystal-draped mirrored column above reception tables"),
    "pf29": ("llx-pf29", 1000, 1500, [600, 1000], "A towering white floral centerpiece on a gold stand"),
    "pf30": ("llx-pf30", 1000, 1500, [600, 1000], "White florals and candles on mirrored stands at night"),
}


def img(key, sizes, cls="frame__img", eager=False, extra=""):
    pid, w, h, widths, alt = PHOTOS[key]

    def src(width):
        return f"assets/img/{FILES.get(pid, 'photo-' + pid)}-{width}.webp"

    srcset = ", ".join(f"{src(x)} {x}w" for x in widths)
    source = 'data-source="client"' if pid.startswith("llx") else 'data-source="stand-in" data-subject="stand-in"'
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    klass = f'class="{cls}" ' if cls else ""
    return (f'<img {klass}src="{src(widths[-1])}" srcset="{srcset}" sizes="{sizes}" width="{w}" '
            f'height="{h}" alt="{alt}" {load} {extra} {source}>')


ARROW = ('<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/>'
         '<path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>')


def button(kind="primary", label=ACTION, href=FORM, more=""):
    arrow = ARROW if kind.startswith("primary") else ""
    return f'<a class="btn btn--{kind} {more}" href="{href}">{label}{arrow}</a>'


LOGO = ('<a class="nav__logo" href="index.html" aria-label="Lola Lux Experience, home">'
        '<span class="mark" data-mark="ring" aria-hidden="true"></span>'
        '<span class="logo__words"><span class="logo__name">Lola Lux</span><span class="logo__sub">Experience</span></span></a>')


def head(hid, eyebrow, title, sub="", klass="section-head"):
    line = f"<p>{sub}</p>" if sub else ""
    return f'<div class="{klass}"><p class="eyebrow">{eyebrow}</p><h2 id="{hid}">{title}</h2>{line}</div>'


def header(current, cta):
    links = "".join(
        f'<div class="nav__item"><a class="nav__link" href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></div>'
        for h, t in NAV)
    return f'''<header class="nav nav--centre">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    {LOGO}
    <nav class="nav__links" aria-label="Main">{links}</nav>
    <div class="nav__actions">{cta}</div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
  </div>
</header>'''


def hero(title, lead, photo, second, facts=(), primary=""):
    strip = ("<ul class=\"hero-facts\">" + "".join(f"<li>{f}</li>" for f in facts) + "</ul>") if facts else ""
    return f'''<section class="hero hero--split" data-enter aria-labelledby="hero-h">
  <div class="wrap">
    <div class="hero-text grid hero-split">
      <div class="hero-copy span-5">
        <h1 id="hero-h">{title}</h1>
        <p class="t-lead">{lead}</p>
        <div class="btn-row">{primary}{button("secondary", second[1], second[0])}</div>
        {strip}
      </div>
      <div class="hero-visual frame frame--photo span-6 start-7">
        {img(photo, "(max-width: 639px) 190vw, 80vw", eager=True)}
      </div>
    </div>
  </div>
</section>'''


SOCIALS = (f'<a href="{INSTAGRAM_URL}" aria-label="Lola Lux Experience on Instagram">{IG_ICON}</a>'
           + (f'<a href="{TIKTOK_URL}" aria-label="Lola Lux Experience on TikTok">{TIKTOK_ICON}</a>' if TIKTOK_URL else ""))
_contact = [f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else "",
            f'<a href="tel:{re.sub(r"[^0-9+]", "", PHONE)}">{PHONE}</a>' if PHONE else "",
            "Serving " + ", ".join(AREA_SERVED[:-1]) + " and " + AREA_SERVED[-1]]
CONTACT = '<p class="footer__contact">' + " &middot; ".join(c for c in _contact if c) + "</p>"


def footer(title=None, line="", photo=None, href=FORM, label=ACTION):
    if title is None:
        close = ""
        klass = "footer closing"
    elif photo:
        close = f'''<div class="closing__cta close--photo">
      <div class="section-head--split"><div><p class="eyebrow">Next step</p><h2 id="close-h">{title}</h2><p class="t-lead">{line}</p></div>{button(label=label, href=href)}</div>
      <div class="close__media">{img(photo, "(max-width: 639px) 190vw, 100vw", cls="")}</div>
    </div>'''
        klass = "footer closing"
    else:
        close = f'''<div class="closing__cta close--type">
      <div class="section-head section-head--center"><p class="eyebrow">Next step</p><h2 id="close-h">{title}</h2><p>{line}</p></div>
      <div class="btn-row">{button("primary", label, href, more="btn--xl")}</div>
    </div>'''
        klass = "footer closing"
    return f'''<footer class="{klass}" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    {close}
    <div class="closing__links">
      <div class="grid">
        <div class="span-6 stack-4">{LOGO}<p class="footer__lede">Extraordinary by design. <em>Unforgettable by experience.</em></p></div>
        <div class="span-3 footer__col"><h3>Company</h3><ul><li><a href="about.html">About LLX</a></li><li><a href="services.html">Services</a></li><li><a href="portfolio.html">Portfolio</a></li></ul></div>
        <div class="span-3 footer__col"><h3>See more</h3><ul><li><a href="inquiry.html">Inquiry</a></li><li><a href="christmas-gift.html">The Ultimate Christmas Gift</a></li></ul></div>
      </div>
      {CONTACT}
      <div class="footer__legal">
        <span>&copy; 2026 {LEGAL}</span>
        <div class="socials">{SOCIALS}</div>
        <a class="credits" href="credits.html">Photo credits</a>
      </div>
    </div>
  </div>
</footer>'''


COMPOUND = re.compile(r"[\w$,.]+(?:(?:-|&ndash;|\u2013)[\w$,.+]+)+")


def keep_whole(html):
    """Wrap hyphenated words (large-scale, $10,000&ndash;$14,999) so a line never breaks inside them.
    Only visible text is touched: tags, attributes, scripts and styles are left as they are."""
    parts = re.split(r"(<script.*?</script>|<style.*?</style>|<option.*?</option>|<[^>]+>)", html, flags=re.S)
    return "".join(x if i % 2 else COMPOUND.sub(lambda m: f'<span class="nobr">{m.group(0)}</span>', x)
                   for i, x in enumerate(parts))


def url(filename):
    """The page's full address on the live site ("" until SITE_URL is set)."""
    if not SITE_URL:
        return ""
    return SITE_URL + "/" + ("" if filename == "index.html" else filename)


def page(filename, title, description, body, foot, moment=False, cta=None, schema=(), index=True, base=False):
    cta = cta or button()
    share = (SITE_URL + "/share.jpg") if SITE_URL else "share.jpg"
    seo = []
    if url(filename) and index:
        seo += [f'<link rel="canonical" href="{url(filename)}">', f'<meta property="og:url" content="{url(filename)}">']
    if not index:
        seo.append('<meta name="robots" content="noindex">')
    for data in schema:
        seo.append('<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>")
    seo = "\n".join(seo)
    body, foot = keep_whole(body), keep_whole(foot)
    preload = ('<script>document.documentElement.classList.add(\'mo-js\');setTimeout(()=>document.documentElement.classList.add(\'mo-safe\'),2500)</script>\n'
               '<link rel="modulepreload" href="assets/moments/moments.js">\n'
               '<link rel="modulepreload" href="assets/moments/lib.js">\n'
               '<link rel="modulepreload" href="assets/moments/photo-chapters/moment.js">') if moment else ""
    lightbox = '<script type="module" src="assets/lightbox.js"></script>\n' if "pf-open" in body else ""
    (ROOT / filename).write_text(f'''<!doctype html>
<html lang="en" data-type="service" data-radius="soft" data-buttons="arrow" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{'<base href="/">' if base else ""}
<title>{title}</title>
<meta name="description" content="{description}">
{seo}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{share}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A couple's first dance beneath white floral arches, designed by Lola Lux Experience">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{share}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#f7f3e8">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Instrument+Sans:wdth,wght@75..100,400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
{preload}
</head>
<body>
{header(filename, cta)}
<main id="top">
{body}
</main>
{foot}
<nav class="actionbar" aria-label="Quick actions">{cta}</nav>
<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
{lightbox}</body>
</html>
''')


# ---------- Business details for search engines (schema.org, read by Google) ----------
def _plain(html):
    return re.sub(r"<[^>]+>", "", html).replace("&rsquo;", "\u2019").replace("&ldquo;", "\u201c").replace("&rdquo;", "\u201d") \
        .replace("&ndash;", "\u2013").replace("&amp;", "&").replace("&eacute;", "\u00e9")


BUSINESS = {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "name": NAME,
    "legalName": LEGAL,
    "description": "Luxury event design and floral artistry studio for weddings and celebrations.",
    "slogan": "Extraordinary by design. Unforgettable by experience.",
    "foundingDate": "2019",
    "founder": {"@type": "Person", "name": "Elizabeth \u201cLola\u201d Adeigbe", "jobTitle": "Founder & Creative Director"},
    "areaServed": [{"@type": "AdministrativeArea", "name": a} for a in AREA_SERVED],
    "priceRange": "$$$$",
    "sameAs": [u for u in (INSTAGRAM_URL, TIKTOK_URL) if u],
    "knowsAbout": ["Wedding design", "Event design", "Floral design", "Floral installations", "Tablescape styling",
                   "Event draping", "Event lighting"],
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}}
                   for n in ("Floral Design & Artistry", "Full Event Design & Conceptualization")],
}
if SITE_URL:
    BUSINESS.update({"url": SITE_URL + "/", "image": SITE_URL + "/share.jpg", "logo": SITE_URL + "/apple-touch-icon.png"})
if EMAIL:
    BUSINESS["email"] = EMAIL
if PHONE:
    BUSINESS["telephone"] = PHONE

# ---------- Home ----------
def card(href, photo, name, line, num):
    return f'''<a class="card card--open span-4" href="{href}">
  <div class="frame frame--photo frame--portrait">{img(photo, "(max-width: 639px) 100vw, 33vw")}</div>
  <span class="card__num">{num}</span><h3>{name}</h3><p>{line}</p>
</a>'''


# The landing photograph is Lola's own (from her website doc): the words sit over the light drapes.
FIRST_DANCE = ('<img class="hero__bg" src="assets/img/first-dance-white-floral-arch-ballroom-wedding-1440.webp" '
               'srcset="assets/img/first-dance-white-floral-arch-ballroom-wedding-640.webp 640w, assets/img/first-dance-white-floral-arch-ballroom-wedding-960.webp 960w, '
               'assets/img/first-dance-white-floral-arch-ballroom-wedding-1440.webp 1440w, assets/img/first-dance-white-floral-arch-ballroom-wedding-2048.webp 2048w" '
               'sizes="(max-width: 639px) 180vw, (max-width: 1023px) 140vw, 120vw" '
               'width="2048" height="1537" alt="A couple&rsquo;s first dance on a cloud of low fog, framed by white floral arches and ivory draping" '
               'fetchpriority="high" data-source="client">')
home = f'''<section class="hero hero--photo hero--llx" data-enter data-calm="right" aria-labelledby="hero-h">
  {FIRST_DANCE}
  <div class="wrap"><div class="hero-text">
    <div class="hero__text">
      <h1 id="hero-h">Extraordinary by design. <em>Unforgettable by experience.</em></h1>
      <p class="t-lead">Lola Lux Experience is a luxury event design and floral artistry studio in Washington, DC, founded in 2019 by Elizabeth &ldquo;Lola&rdquo; Adeigbe.</p>
      <div class="btn-row">{button(label=BRAND_ACTION)}{button("secondary", "See the portfolio", "portfolio.html")}</div>
    </div>
  </div></div>
</section>'''
home += f'''
<section class="section" id="services" aria-labelledby="services-h">
  <div class="wrap">
    {head("services-h", "The experiences", "Florals, full event design <em>and a Christmas gift</em>")}
    <div class="grid cards-3">
      {card("services.html#floral", "dining", "Floral Design &amp; Artistry", "Fresh and silk arrangements, sculptural compositions and large-scale floral installations.", "01")}
      {card("services.html#design", "hall", "Full Event Design", "Creative direction, floor plans, fabrication, draping and lighting for your whole event.", "02")}
      {card("christmas-gift.html", "hands", "The Ultimate Christmas Gift", "For 2027 couples: one wedding design experience valued at $30,000.", "03")}
    </div>
  </div>
</section>
<section class="section" id="process" data-moment="photo-chapters" aria-labelledby="process-h">
  <div class="wrap mo-ph">
    <div class="mo-ph__head"><p class="eyebrow">From concept to extraordinary</p><h2 id="process-h">How a full design <em>comes together</em></h2><p>Three stages, from first inspiration to the final transformation.</p></div>
    <ol class="mo-ph__list">
      <li class="mo-ph__ch"><figure class="mo-ph__pic">{img("dessert", "(max-width: 639px) 240vw, 100vw", cls="")}</figure>
        <h3>Creative direction</h3><p>Mood boards and design presentations set the color palette and aesthetic of your event.</p></li>
      <li class="mo-ph__ch"><figure class="mo-ph__pic">{img("altar", "(max-width: 639px) 240vw, 100vw", cls="")}</figure>
        <h3>Floor plans and renderings</h3><p>Spatial design and event renderings show the room before anything is built.</p></li>
      <li class="mo-ph__ch"><figure class="mo-ph__pic">{img("terrace", "(max-width: 639px) 240vw, 100vw", cls="")}</figure>
        <h3>Installation and styling</h3><p>Florals, fabrication, draping and lighting are installed, styled and broken down for you.</p></li>
    </ol>
  </div>
</section>'''
page("index.html", f"Luxury Event Design & Florals in Washington, DC | {NAME}",
     "Luxury wedding and event design and floral artistry in Washington, DC, Maryland and Virginia. Full event design, floral installations and tablescapes by Lola Lux Experience.",
     home, footer("Our vision. Our artistry. <em>Endless possibilities.</em>", "Together, let&rsquo;s create something extraordinary.", "lights"), moment=True,
     schema=[BUSINESS])

# ---------- About LLX ----------
about = hero("Meet Lola, <em>the designer</em>",
             "Elizabeth &ldquo;Lola&rdquo; Adeigbe is the founder and creative director of Lola Lux Experience, the event design studio she founded in 2019.",
             "lola", ("services.html", "See the services"), ("Founder &amp; Creative Director", "Founded 2019", "Washington, DC metro"))
about += f'''
<section class="section ground-sage" id="story" aria-labelledby="story-h">
  <div class="wrap">
    {head("story-h", "Her story", "A passion for <em>transforming spaces</em>")}
    <div class="grid grid--top fill">
      <ul class="rows span-6">
        <li><span class="rows__name">Where it began</span><p>Born and raised in the Washington, DC metropolitan area, Lola found her passion for design and event production in college.</p></li>
        <li><span class="rows__name">Lola Lux Experience</span><p>After years of building her craft, she founded the studio in 2019 to redefine the art of celebration.</p></li>
        <li><span class="rows__name">Her signature</span><p>Refined elegance, bold creativity and intentional details, so every project is distinctive and deeply personal.</p></li>
        <li><span class="rows__name">Every scale</span><p>From intimate celebrations to grand-scale productions, the aim is the same: visions turned into extraordinary experiences.</p></li>
      </ul>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("cake", "(max-width: 639px) 100vw, 50vw")}</div>
    </div>
  </div>
</section>
<section class="section ground-inverse" id="belief" aria-labelledby="belief-h">
  <div class="wrap">
    <div class="grid grid--top fill">
      <div class="span-6 belief">
        <p class="eyebrow">In her words</p>
        <h2 id="belief-h" class="belief__quote">&ldquo;I don&rsquo;t just design celebrations. I create experiences that are meant to be <em>felt, experienced and remembered.</em>&rdquo;</h2>
        <p class="belief__who">Lola Adeigbe, Founder &amp; Creative Director</p>
        <p class="belief__line">Exceptional design goes beyond what meets the eye: it is how a space makes you feel, the emotions it evokes and the memories it leaves behind.</p>
      </div>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("lights", "(max-width: 639px) 100vw, 50vw")}</div>
    </div>
  </div>
</section>'''
page("about.html", f"About Lola Adeigbe, Event Designer | {NAME}",
     "Meet Elizabeth &ldquo;Lola&rdquo; Adeigbe, the Washington, DC event designer who founded Lola Lux Experience in 2019 to create luxury weddings and celebrations.",
     about, footer("Tell us about <em>your celebration</em>", "Share the celebration you envision in our inquiry form."))

# ---------- Services ----------
def checks(items):
    return '<ul class="checks svc-list">' + "".join(f"<li><span>{i}</span></li>" for i in items) + "</ul>"


FLORAL = ["Bespoke fresh and luxury silk floral arrangements", "Sculptural floral compositions",
          "Large-scale floral installations", "Suspended floral designs", "Floral arches and statement pieces",
          "Luxury centerpieces and tablescape florals", "Immersive floral environments"]
DESIGN = ["Creative direction and conceptual development", "Custom color palettes and aesthetic development",
          "Mood boards and design presentations", "Floor plans and spatial design", "Event design renderings",
          "Floral design and tablescape styling", "Custom fabrication and statement installations",
          "Ceiling and wall draping", "Event lighting and production", "Furniture and specialty rental curation",
          "Installation, styling and breakdown"]

services = hero("Luxury event design <em>and floral artistry</em>",
                "Floral Design &amp; Artistry, and Full Event Design &amp; Conceptualization, for weddings and celebrations in Washington, DC, Maryland and Virginia.",
                "cake", ("#floral", "Compare the services"), ("Florals only", "Full event design"))
services += f'''
<section class="section" id="floral" aria-labelledby="floral-h">
  <div class="wrap">
    {head("floral-h", "Floral Design &amp; Artistry", "The art of <em>extraordinary florals</em>",
          "Color, texture, movement and dimension, composed into florals that transform a space. From refined compositions to dramatic sculptural installations.")}
    <div class="grid grid--top fill">
      <div class="span-6 svc-copy">
        {checks(FLORAL)}
        <p class="svc-note"><strong>Florals only.</strong> For clients, event planners and designers who want a dedicated floral design partner without full event design services.</p>
        <p class="svc-link"><a href="portfolio.html#tropical">See floral work in the portfolio</a></p>
      </div>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("garden", "(max-width: 639px) 100vw, 50vw")}</div>
    </div>
  </div>
</section>
<section class="section ground-sage" id="design" aria-labelledby="design-h">
  <div class="wrap">
    {head("design-h", "Full Event Design &amp; Conceptualization", "From concept <em>to extraordinary</em>",
          "Our signature full service: the creative direction, design and visual execution of your entire event, in one cohesive and immersive environment.")}
    <div class="grid grid--top fill">
      <div class="span-7 svc-copy">{checks(DESIGN)}<p class="svc-link"><a href="portfolio.html#ballroom">See a full ballroom wedding design</a></p></div>
      <div class="frame frame--photo frame--fill span-5 start-8">{img("hall", "(max-width: 639px) 100vw, 40vw")}</div>
    </div>
  </div>
</section>
<section class="section" id="investment" aria-labelledby="investment-h">
  <div class="wrap">
    {head("investment-h", "Full event design", "The <em>investment</em>")}
    <div class="grid grid--top fill">
      <ul class="rows span-6">
        <li><span class="rows__name">The creative design fee</span><p>Covers the conceptual development, creative direction and design planning of your event.</p></li>
        <li><span class="rows__name">Quoted to your design</span><p>Florals, production, custom fabrication, rentals and installation are quoted individually from the approved design.</p></li>
        <li><span class="rows__name">For full-service clients</span><p>Production, fabrication and rentals are offered only with full event design, never on their own.</p></li>
      </ul>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("banquet", "(max-width: 639px) 100vw, 50vw")}</div>
    </div>
  </div>
</section>'''
page("services.html", f"Wedding & Event Design and Florals, DC, MD, VA | {NAME}",
     "Luxury floral design and full event design for weddings and celebrations in Washington, DC, Maryland and Virginia: florals, installations, draping, lighting and tablescapes.",
     services, footer("Florals or <em>a full transformation</em>", "Tell us which you envision in our inquiry form."))


# ---------- Portfolio (Lola's own photographs, from her website doc) ----------
def strip(items):
    """items: (photo key, columns of 12) on the page grid"""
    def sizes(k, n):
        _, w, h, _, _ = PHOTOS[k]
        if n >= 4 or w > h:  # full width below 1024, or a landscape cropped into a tall frame
            return f"(max-width: 1023px) 100vw, {max(45, round(n / 12 * 90))}vw"
        return f"(max-width: 1023px) 50vw, {round(n / 12 * 90)}vw"
    # each photo is a button that opens it large in the photo viewer (assets/lightbox.js)
    return "".join(f'<figure class="span-{n}"><button class="pf-open" type="button" aria-label="Enlarge photo: {PHOTOS[k][4]}">'
                   f'{img(k, sizes(k, n), cls="")}</button></figure>' for k, n in items)


portfolio = hero("A portfolio of <em>event design and florals</em>",
                 "Tablescapes, ceremony settings, florals and lighting from celebrations large and small.",
                 "pf19", ("#ballroom", "See the work"))
portfolio += f'''
<section class="section" style="--h: 2" id="ballroom" aria-labelledby="ballroom-h">
  <div class="wrap">
    {head("ballroom-h", "White and gold", "A white and gold <em>ballroom wedding</em>")}
    <div class="grid wall pf-grid pf-grid--rows">{strip([("pf14", 6), ("pf16", 3), ("pf17", 3), ("pf22", 3), ("pf20", 3), ("pf18", 6)])}</div>
  </div>
</section>
<section class="section ground-inverse" id="tropical" aria-labelledby="tropical-h">
  <div class="wrap">
    {head("tropical-h", "Color after dark", "Tropical florals <em>and evening tablescapes</em>")}
    <div class="grid wall pf-grid pf-grid--mixed">{strip([("pf06", 4), ("pf08", 2), ("pf10", 2), ("pf07", 2), ("pf09", 2)])}</div>
  </div>
</section>
<section class="section ground-sage" id="ivory" aria-labelledby="ivory-h">
  <div class="wrap">
    {head("ivory-h", "Ivory and white", "Ivory florals <em>and ceremony settings</em>")}
    <div class="grid wall pf-grid">{strip([("pf01", 3), ("pf02", 3), ("pf05", 3), ("pf04", 3)])}</div>
  </div>
</section>
<section class="section ground-inverse" style="--h: 2" id="glamour" aria-labelledby="glamour-h">
  <div class="wrap">
    {head("glamour-h", "Evening glamour", "Mirrors, crystal <em>and towering florals</em>")}
    <div class="grid wall pf-grid pf-grid--rows">{strip([("pf27", 6), ("pf29", 3), ("pf30", 3), ("pf28", 3), ("pf24", 6), ("pf25", 3)])}</div>
  </div>
</section>'''
page("portfolio.html", f"Wedding & Event Design Portfolio | {NAME}",
     "See luxury weddings and events designed by Lola Lux Experience: ballroom weddings, floral arches, centerpieces, tropical florals and evening tablescapes.",
     portfolio, footer("Imagine <em>your celebration</em>", "Bring the pictures you love to your inquiry."))

# ---------- Inquiry (the HoneyBook form, shown in a frame on the page) ----------
inquiry = f'''<section class="section inquiry" id="inquire" data-enter aria-labelledby="hero-h" style="height:auto">
  <div class="wrap" style="height:auto">
    <div class="grid grid--top inquiry__grid">
      <div class="inquiry__copy span-5">
        <p class="eyebrow">Inquiry</p>
        <h1 id="hero-h">Our vision. Our artistry. <em>Endless possibilities.</em></h1>
        <p class="t-lead">Whether you envision a complete spatial transformation or a distinctive floral experience, tell us about your celebration in the form.</p>
        <ul class="rows inquiry__rows">
          <li><span class="rows__name">Floral Design &amp; Artistry</span><p>A dedicated floral design partner, for clients, planners and designers.</p></li>
          <li><span class="rows__name">Full Event Design &amp; Conceptualization</span><p>Creative direction, design and visual execution of your entire event.</p></li>
          <li><span class="rows__name">The Ultimate Christmas Gift</span><p>For couples marrying in 2027. <a href="christmas-gift.html#apply">Apply by December 25, 2026</a>.</p></li>
        </ul>
        <p class="inquiry__more"><a href="services.html">Compare the services</a></p>
      </div>
      <div class="inquiry__form span-7 start-6">
        {HONEYBOOK_EMBED}
        <p class="inquiry__fallback">Form not showing? <a href="{HONEYBOOK_URL}" target="_blank" rel="noopener">Open it in a new tab</a>.</p>
      </div>
    </div>
  </div>
</section>'''
page("inquiry.html", f"Book Your Event Design Consultation | {NAME}",
     "Start your inquiry with Lola Lux Experience for luxury wedding and event design or florals in Washington, DC, Maryland and Virginia.",
     inquiry, footer(), cta=button(href="#inquire"))

# ---------- The Ultimate Christmas Gift ----------
def field(name, label, error="", kind="text", required=True, auto="off", extra="", full=False):
    req = "required" if required else ""
    err = f'aria-describedby="r-{name}-err"' if required else ""
    line = f'<p class="field__error" id="r-{name}-err" hidden>{error}</p>' if required else ""
    klass = "field field--full" if full else "field"
    return (f'<div class="{klass}"><label for="r-{name}">{label}</label>'
            f'<input id="r-{name}" name="{name}" type="{kind}" autocomplete="{auto}" {extra} {req} {err}>{line}</div>')


INVESTMENT = ["$10,000&ndash;$14,999", "$15,000&ndash;$19,999", "$20,000&ndash;$29,999", "$30,000&ndash;$39,999", "$40,000+"]
ACKS = [
    "I confirm that my wedding meets the campaign&rsquo;s eligibility requirements.",
    "I understand that the minimum wedding design investment is $10,000.",
    "I understand that my $1,500 invoice must be paid within 24 hours of receipt and no later than December 25, 2026.",
    "I understand that if I am not selected for the grand gift, my full $1,500 payment will be applied toward my contracted 2027 wedding investment.",
    "I understand that the $30,000 grand gift is inclusive of the winning couple&rsquo;s $1,500 payment.",
    "I understand that raffle ticket purchases are final sale, non-refundable and non-transferable, subject to applicable law.",
    'I have read and agree to the <a href="christmas-gift-terms.html">official rules, eligibility requirements and terms and conditions</a>.',
]
ELIGIBILITY = [
    "Your wedding takes place in 2027, excluding January, February, March and August 2027.",
    "Your wedding takes place in Washington, DC, Maryland, Virginia or Delaware.",
    "You have a confirmed wedding date and contracted wedding venue when you apply.",
    "You have a professional wedding planner or coordinator.",
    "Your wedding date is available on the Lola Lux Experience calendar.",
    "You are seeking full-service wedding design and conceptualization.",
    "You are prepared to meet the minimum wedding design investment of $10,000.",
    "You complete the official application and receive approval.",
    "You pay your $1,500 invoice within 24 hours of receiving it.",
    "All payments and booking documents are complete by December 25, 2026.",
]

ENDPOINT = RAFFLE_FORM_ENDPOINT or "/christmas-gift-applications"
FAILED = ("Not sent. Your answers are still here; try again." if RAFFLE_FORM_ENDPOINT
          else "The application is not open yet, so nothing was sent.")
SENT = ("Your application has been received! Thank you for applying for The Ultimate Christmas Gift. "
        "Our team will review it and contact you about eligibility and next steps. Please watch your email closely: "
        "approved couples have 24 hours to complete their participation payment. The LLX Collective")

options = "".join(f'<option value="{o.replace("&ndash;", "-")}">{o}</option>' for o in INVESTMENT)
acks = "".join(
    f'<label class="ack"><input type="checkbox" name="ack_{i}" value="yes" required aria-describedby="r-acks-err"><span>{a}</span></label>'
    for i, a in enumerate(ACKS, 1))
gift_form = (
    f'<form class="form" action="{ENDPOINT}" method="post" data-endpoint="{ENDPOINT}" '
    f'data-sent="{SENT}" data-failed="{FAILED}" data-fix="Check the marked answers." novalidate>'
    + field("your_name", "Your full name", "Write your first and last name.", auto="name")
    + field("partner_name", "Your partner&rsquo;s full name", "Write your partner&rsquo;s first and last name.")
    + field("email", "Email", "Write an email address with an @.", kind="email", auto="email")
    + field("phone", "Phone number", "Write a number we can reach you on.", kind="tel", auto="tel")
    + field("wedding_date", "Wedding date (April to December 2027, not August)", "Choose an eligible 2027 date.", kind="date",
            extra='min="2027-04-01" max="2027-12-31"')
    + field("venue_name", "Wedding venue name", "Write your venue&rsquo;s name.")
    + field("venue_address", "Wedding venue address", "Write the venue&rsquo;s address.", auto="street-address")
    + field("guest_count", "Anticipated guest count", "Write the number of guests.", kind="number",
            extra='min="1" inputmode="numeric"')
    + field("planner", "Wedding planner or coordinator (name and company)", "Write your planner or coordinator.", full=True)
    + '<div class="field field--full"><label for="r-investment">Anticipated wedding design and d&eacute;cor investment</label>'
      f'<select id="r-investment" name="investment" required aria-describedby="r-investment-err"><option value="">Choose a range</option>{options}</select>'
      '<p class="field__error" id="r-investment-err" hidden>Choose a range.</p></div>'
    + '<div class="field field--full"><label for="r-vision">Briefly describe your wedding vision</label>'
      '<textarea id="r-vision" name="vision"></textarea></div>'
    + f'<fieldset class="acks field--full"><legend>Required acknowledgments</legend>{acks}'
      '<p class="field__error" id="r-acks-err" hidden>Check each acknowledgment to apply.</p></fieldset>'
    + '<input type="text" name="company_website" tabindex="-1" autocomplete="off" aria-hidden="true" hidden>'
    + f'<div class="btn-row"><button class="btn btn--primary" type="submit">Send our application{ARROW}</button></div>'
      '<p class="form__status" role="status" data-form-status></p></form>')

FAQ = [
    ("What is The Ultimate Christmas Gift?", ["An exclusive holiday campaign presented by Lola Lux Experience, offering one extraordinary couple a luxury wedding design and production experience valued at $30,000.", "Participation is limited to 15 approved couples celebrating their weddings in 2027."]),
    ("When does the campaign begin and end?", ["The campaign begins on December 20, 2026, and concludes on December 25, 2026. All required payments and booking documentation must be completed by December 25, 2026."]),
    ("How much does it cost to participate?", ["The participation payment is $1,500 per approved couple. Payment is requested only after your application has been reviewed and approved."]),
    ("Does submitting an application guarantee participation?", ["No. All applications are subject to eligibility verification, wedding date availability and approval by Lola Lux Experience."]),
    ("How long do we have to complete our payment?", ["Approved couples must pay their $1,500 raffle invoice within 24 hours of receipt and no later than December 25, 2026.", "Failure to complete payment within the designated timeframe may result in your opportunity being extended to another eligible couple."]),
    ("What happens if we are not selected for the grand gift?", ["Your entire $1,500 payment will be applied toward your contracted 2027 wedding investment with Lola Lux Experience.", "Your payment is not an additional fee. It is credited toward your total wedding balance."]),
    ("What happens to our $1,500 payment if we win?", ["Your $1,500 payment will be applied toward the $30,000 luxury wedding design and production experience. Lola Lux Experience will gift the remaining $28,500 in services."]),
    ("Is there a minimum wedding investment?", ["Yes. Lola Lux Experience requires a minimum wedding design investment of $10,000.", "For example, if your contracted wedding design investment is $10,000 and you are not selected for the grand gift, your $1,500 payment will be credited toward your balance, leaving a remaining investment of $8,500."]),
    ("What services are included in the grand gift?", ["The grand gift may include full wedding design and conceptualization, floral artistry, luxury tablescape styling, custom installations, fabrication, draping, lighting, specialty rentals and event production.", "Your final experience will be individually curated during the design development process, within the $30,000 total experience value."]),
    ("Are all 2027 wedding dates eligible?", ["The campaign is open to weddings taking place in 2027, excluding January, February, March and August. All wedding dates are subject to Lola Lux Experience&rsquo;s availability."]),
    ("What wedding locations are eligible?", ["Weddings must take place within Washington, DC, Maryland, Virginia or Delaware."]),
    ("Can we apply without a confirmed wedding venue?", ["No. All applicants must have a confirmed wedding date and contracted wedding venue at the time of application."]),
    ("Do we need a wedding planner or coordinator?", ["Yes. All participating couples must have a professional wedding planner or wedding coordinator.", "Lola Lux Experience specializes in wedding design and production. Wedding planning and coordination services are not included in the grand gift."]),
    ("Can we participate if our wedding has more than 200 guests?", ["Yes. The grand gift is designed to accommodate weddings of up to 200 guests. Additional guest-related design and production requirements will be quoted separately."]),
    ("Can we customize our wedding design if we win?", ["Absolutely. Every LLX wedding experience is individually curated. Our team will work with you to develop a personalized design that reflects your vision, aesthetic and love story within the approved grand gift value."]),
    ("What if our desired wedding design exceeds $30,000?", ["You may enhance your wedding experience beyond the grand gift value. Any additional services, upgrades or enhancements exceeding the $30,000 total value will be quoted separately."]),
    ("Are raffle tickets refundable?", ["All raffle ticket purchases are final sale, non-refundable and non-transferable, except where otherwise required by applicable law."]),
    ("Can we change our wedding date after securing our booking?", ["All requested date changes must be submitted in writing and are subject to Lola Lux Experience&rsquo;s availability and approval.", "The new wedding date must remain within the eligible 2027 wedding dates."]),
    ("Can we transfer our booking or grand gift to another couple?", ["No. All bookings, payments, promotional credits and grand gift winnings are strictly non-transferable to another individual, couple or event."]),
    ("Can we receive the grand gift in cash?", ["No. The grand gift is exclusively applicable toward approved wedding design and production services and has no cash redemption value."]),
    ("How will the winning couple be selected?", ["One winning couple will be randomly selected from all eligible entries in accordance with the final approved campaign rules on December 31, 2026."]),
    ("How will we know if we have won?", ["The winning couple will be notified privately via email, using the email address provided on their application, on December 31, 2026.", "All other participating couples will receive email confirmation regarding their $1,500 wedding credit."]),
    ("Will the winning couple be publicly announced?", ["No. To honor the winning couple&rsquo;s privacy and preserve the exclusivity of their wedding experience, Lola Lux Experience will not publicly announce their identity before their wedding has taken place, except where required by law.", "Following the wedding, their extraordinary experience may be showcased on our website and/or social media."]),
    ("How do we apply?", ["Complete The Ultimate Christmas Gift application on this page. Our team will review your application and contact you regarding your eligibility, wedding date availability and next steps."]),
]
FAQ_SCHEMA = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": " ".join(_plain(x) for x in a)}}
    for q, a in FAQ]}
faq_items = "".join(
    '<div class="faq__item"><h3>' + q + '</h3>' + "".join(f"<p>{x}</p>" for x in a) + '</div>' for q, a in FAQ)

apply = button("primary", GIFT_ACTION, "#apply")
gift = f'''<section class="hero hero--split" data-enter aria-labelledby="hero-h">
  <div class="wrap">
    <div class="hero-text grid hero-split">
      <div class="hero-copy span-5">
        <h1 id="hero-h">An extraordinary gift. <em>An unforgettable beginning.</em></h1>
        <p class="t-lead">The Ultimate Christmas Gift invites 15 couples marrying in 2027 to secure their wedding with Lola Lux Experience. One couple receives a wedding design and production experience valued at $30,000.</p>
        <div class="btn-row">{apply}{button("secondary", "See how it works", "#how")}</div>
        <ul class="hero-facts"><li>15 couples</li><li>$30,000 grand gift</li><li>Closes December 25, 2026</li></ul>
      </div>
      <div class="hero-visual frame frame--photo span-6 start-7">{img("hands", "(max-width: 639px) 190vw, 80vw", eager=True)}</div>
    </div>
  </div>
</section>
<section class="section ground-sage" id="value" aria-labelledby="value-h">
  <div class="wrap">
    {head("value-h", "Every couple receives value", "An investment <em>in your forever</em>")}
    <div class="grid grid--top fill">
      <div class="span-6 svc-copy">
        <dl class="stats gift-stats">
          <div><dt>Grand gift value</dt><dd class="t-stat">$30,000</dd></div>
          <div><dt>Applied to your wedding</dt><dd class="t-stat">$1,500</dd></div>
          <div><dt>Couples invited</dt><dd class="t-stat">15</dd></div>
        </dl>
        <p>Couples not selected for the grand gift have their entire $1,500 payment applied toward their contracted 2027 wedding investment. It is not an additional fee: it is an investment toward your celebration.</p>
        <p class="svc-note">A minimum wedding design investment of $10,000 applies.</p>
      </div>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("garden", "(max-width: 639px) 100vw, 50vw")}</div>
    </div>
  </div>
</section>
<section class="section" id="how" aria-labelledby="how-h">
  <div class="wrap">
    {head("how-h", "How it works", "Five steps. <em>One extraordinary gift.</em>")}
    <div class="grid grid--top fill">
      <ul class="rows span-6">
        <li><span class="rows__name">Apply for the experience</span><p>Complete the application with your wedding details.</p></li>
        <li><span class="rows__name">Application review</span><p>We confirm eligibility, date availability and fit with our full-service wedding design.</p></li>
        <li><span class="rows__name">Receive your invitation</span><p>Approved couples receive an exclusive invitation and a $1,500 raffle invoice.</p></li>
        <li><span class="rows__name">Secure your wedding</span><p>Pay within 24 hours and finish your booking documents by December 25, 2026.</p></li>
        <li><span class="rows__name">The grand gift reveal</span><p>On December 31, 2026 one couple is selected and told privately by email; every other couple is told their $1,500 is applied to their wedding.</p></li>
      </ul>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("altar", "(max-width: 639px) 190vw, 50vw")}</div>
    </div>
  </div>
</section>
<section class="section ground-inverse" id="eligibility" aria-labelledby="eligibility-h">
  <div class="wrap">
    {head("eligibility-h", "Eligibility requirements", "Is this experience <em>for you?</em>")}
    <ul class="checks elig-list">{"".join(f"<li><span>{e}</span></li>" for e in ELIGIBILITY)}</ul>
    <p class="elig-note">Limited to 15 approved couples, one entry per couple. Weddings over 200 guests may take part; design and production beyond the grand gift scope is quoted separately. <a href="christmas-gift-terms.html">Read the official terms and conditions</a>.</p>
  </div>
</section>
<section class="section form-section booking-form" style="--h: 2" id="apply" aria-labelledby="apply-h">
  <div class="wrap">
    {head("apply-h", "The application", "Apply for <em>the experience</em>", "Sending the application is free; approved couples receive their invoice by email.")}
    {gift_form}
  </div>
</section>
<section class="section faq-section" id="faq" aria-labelledby="faq-h" style="height:auto">
  <div class="wrap" style="height:auto">
    {head("faq-h", "FAQ", "Your questions, <em>answered</em>")}
    <div class="faq faq--two">{faq_items}</div>
  </div>
</section>'''
page("christmas-gift.html", f"The Ultimate Christmas Gift for 2027 Couples | {NAME}",
     "15 couples marrying in 2027 secure their wedding with Lola Lux Experience; one receives a $30,000 wedding design experience.",
     gift, footer("Apply for <em>the experience</em>", "Applications close December 25, 2026.", href="#apply", label=GIFT_ACTION), cta=apply,
     schema=[FAQ_SCHEMA])

# ---------- Official terms for the Christmas Gift (text lives in christmas-gift-terms.md) ----------
def md_terms(text):
    out, items = [], []
    for raw in text.strip().splitlines():
        line = raw.strip()
        if line.startswith("- "):
            items.append(f"<li>{line[2:]}</li>")
            continue
        if items:
            out.append("<ul>" + "".join(items) + "</ul>"); items = []
        if line.startswith("### "):
            out.append(f"<h2>{line[4:]}</h2>")
        elif line:
            out.append(f"<p>{line}</p>")
    if items:
        out.append("<ul>" + "".join(items) + "</ul>")
    return "\n".join(out)


terms = f'''<section class="section terms" id="terms" aria-labelledby="terms-h" style="height:auto">
  <div class="wrap" style="height:auto">
    <div class="section-head"><p class="eyebrow">The Ultimate Christmas Gift</p><h1 id="terms-h">Official terms <em>and conditions</em></h1></div>
    <div class="terms__body">{md_terms((ROOT / "christmas-gift-terms.md").read_text())}</div>
  </div>
</section>'''
page("christmas-gift-terms.html", f"Official terms, The Ultimate Christmas Gift: {NAME}",
     "Official rules, eligibility requirements and terms and conditions of The Ultimate Christmas Gift.",
     terms, footer("Apply for <em>the experience</em>", "Applications close December 25, 2026.", href=GIFT_FORM, label=GIFT_ACTION),
     cta=button(label=GIFT_ACTION, href=GIFT_FORM))

# ---------- Photograph credits (the list lives in credits-list.html) ----------
credits = f'''<section class="section" id="credits" aria-labelledby="credits-h" style="height:auto">
  <div class="wrap" style="height:auto">
    <div class="section-head"><h1 id="credits-h">Photograph credits</h1></div>
    {(ROOT / "credits-list.html").read_text()}
  </div>
</section>'''
page("credits.html", f"Photo credits | {NAME}",
     "Photographers, licences and source pages of the photographs on this website.",
     credits, footer(), index=False)
# ---------- Page not found (Vercel shows 404.html for any missing address) ----------
missing = f'''<section class="section notfound" id="notfound" aria-labelledby="hero-h" style="height:auto">
  <div class="wrap" style="height:auto">
    <div class="section-head"><p class="eyebrow">Page not found</p>
      <h1 id="hero-h">This page <em>has moved</em></h1>
      <p>The page you were looking for isn&rsquo;t here. Start from the home page, or see Lola&rsquo;s work.</p></div>
    <div class="btn-row notfound__row">{button(label="Go to the home page", href="index.html")}{button("secondary", "See the portfolio", "portfolio.html")}</div>
  </div>
</section>'''
page("404.html", f"Page not found | {NAME}", "This page isn't here. Visit Lola Lux Experience's home page.",
     missing, footer(), index=False, base=True)

# ---------- robots.txt and sitemap.xml ----------
PUBLIC = ["index.html", "about.html", "services.html", "portfolio.html", "inquiry.html", "christmas-gift.html",
          "christmas-gift-terms.html"]
robots = "User-agent: *\nAllow: /\n"
if SITE_URL:
    robots += f"\nSitemap: {SITE_URL}/sitemap.xml\n"
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{url(f)}</loc></url>\n" for f in PUBLIC) + "</urlset>\n")
elif (ROOT / "sitemap.xml").exists():
    (ROOT / "sitemap.xml").unlink()
(ROOT / "robots.txt").write_text(robots)
print("built 10 pages" + (", sitemap.xml" if SITE_URL else " (set SITE_URL for the sitemap and full addresses)") + " and robots.txt")
