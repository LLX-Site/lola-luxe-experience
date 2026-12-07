#!/usr/bin/env python3
"""Writes the five site pages. Edit this file, then run: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent

# TEMPORARY: replace with the Lola Luxe Experience HoneyBook inquiry link, then rebuild.
HONEYBOOK_URL = "https://www.honeybook.com/"

# TEMPORARY: replace with the company's profile links, then rebuild.
INSTAGRAM_URL = "https://www.instagram.com/"
TIKTOK_URL = "https://www.tiktok.com/"

IG_ICON = '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg>'
TIKTOK_ICON = '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="1.084 -0.481 21.823 25.033" fill="currentColor"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg>'

# TEMPORARY: the address that receives raffle entries (a form service such as Formspree).
# While this is empty the form tells visitors that nothing was sent.
RAFFLE_FORM_ENDPOINT = ""

NAME = "Lola Luxe Experience"
ACTION = "Book a consultation"
NAV = [("about.html", "About"), ("services.html", "Services"),
       ("gallery.html", "Gallery"), ("inquire.html", "Inquire"), ("raffle.html", "Raffle")]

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
}


def img(key, sizes, cls="frame__img", eager=False, extra=""):
    pid, w, h, widths, alt = PHOTOS[key]

    def src(width):
        suffix = "" if width == 1280 else f"-{width}"
        return f"assets/img/photo-{pid}{suffix}.jpg"

    srcset = ", ".join(f"{src(x)} {x}w" for x in widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    klass = f'class="{cls}" ' if cls else ""
    return (f'<img {klass}src="{src(widths[-1])}" srcset="{srcset}" sizes="{sizes}" width="{w}" '
            f'height="{h}" alt="{alt}" {load} {extra} data-source="stand-in" data-subject="stand-in">')


ARROW = ('<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/>'
         '<path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>')


def button(kind="primary", label=ACTION, href=HONEYBOOK_URL, more=""):
    arrow = ARROW if kind.startswith("primary") else ""
    return f'<a class="btn btn--{kind} {more}" href="{href}">{label}{arrow}</a>'


LOGO = ('<a class="nav__logo" href="index.html" aria-label="Lola Luxe Experience, home">'
        '<span class="mark" data-mark="ring" aria-hidden="true"></span>'
        '<span class="logo__words"><span class="logo__name">Lola Luxe</span><span class="logo__sub">Experience</span></span></a>')


def head(hid, eyebrow, title, sub="", klass="section-head"):
    line = f"<p>{sub}</p>" if sub else ""
    return f'<div class="{klass}"><p class="eyebrow">{eyebrow}</p><h2 id="{hid}">{title}</h2>{line}</div>'


def header(current):
    links = "".join(
        f'<div class="nav__item"><a class="nav__link" href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></div>'
        for h, t in NAV)
    return f'''<header class="nav nav--centre">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    {LOGO}
    <nav class="nav__links" aria-label="Main">{links}</nav>
    <div class="nav__actions">{button()}</div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
  </div>
</header>'''


def hero(title, lead, photo, second, facts=()):
    strip = ("<ul class=\"hero-facts\">" + "".join(f"<li>{f}</li>" for f in facts) + "</ul>") if facts else ""
    return f'''<section class="hero hero--split" data-enter aria-labelledby="hero-h">
  <div class="wrap">
    <div class="hero-text grid hero-split">
      <div class="hero-copy span-5">
        <h1 id="hero-h">{title}</h1>
        <p class="t-lead">{lead}</p>
        <div class="btn-row">{button()}{button("secondary", second[1], second[0])}</div>
        {strip}
      </div>
      <div class="hero-visual frame frame--photo span-6 start-7">
        {img(photo, "(max-width: 639px) 190vw, 80vw", eager=True)}
      </div>
    </div>
  </div>
</section>'''


def footer(title, line, photo=None):
    if photo:
        close = f'''<div class="closing__cta close--photo">
      <div class="section-head--split"><div><p class="eyebrow">Next step</p><h2 id="close-h">{title}</h2><p class="t-lead">{line}</p></div>{button()}</div>
      <div class="close__media">{img(photo, "(max-width: 639px) 190vw, 100vw", cls="")}</div>
    </div>'''
        klass = "footer closing"
    else:
        close = f'''<div class="closing__cta close--type">
      <div class="section-head section-head--center"><p class="eyebrow">Next step</p><h2 id="close-h">{title}</h2><p>{line}</p></div>
      <div class="btn-row">{button("primary", more="btn--xl")}</div>
    </div>'''
        klass = "footer closing"
    return f'''<footer class="{klass}" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    {close}
    <div class="closing__links">
      <div class="grid">
        <div class="span-6 stack-4">{LOGO}<p class="footer__lede">Event planning <em>and</em> production.</p></div>
        <div class="span-3 footer__col"><h3>Company</h3><ul><li><a href="about.html">About</a></li><li><a href="services.html">Services</a></li></ul></div>
        <div class="span-3 footer__col"><h3>See more</h3><ul><li><a href="gallery.html">Gallery</a></li><li><a href="inquire.html">Inquire</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; 2026 {NAME}</span>
        <div class="socials"><a href="{INSTAGRAM_URL}" aria-label="Instagram">{IG_ICON}</a><a href="{TIKTOK_URL}" aria-label="TikTok">{TIKTOK_ICON}</a></div>
        <a class="credits" href="credits.html">Photographs via Wikimedia Commons</a>
      </div>
    </div>
  </div>
</footer>'''


def page(filename, title, description, body, foot, moment=False, bar=None):
    preload = ('<script>document.documentElement.classList.add(\'mo-js\');setTimeout(()=>document.documentElement.classList.add(\'mo-safe\'),2500)</script>\n'
               '<link rel="modulepreload" href="assets/moments/moments.js">\n'
               '<link rel="modulepreload" href="assets/moments/lib.js">\n'
               '<link rel="modulepreload" href="assets/moments/photo-chapters/moment.js">') if moment else ""
    (ROOT / filename).write_text(f'''<!doctype html>
<html lang="en" data-type="service" data-radius="soft" data-buttons="arrow" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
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
{header(filename)}
<main id="top">
{body}
</main>
{foot}
<nav class="actionbar" aria-label="Quick actions">{bar or button()}</nav>
<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
</body>
</html>
''')


# ---------- Home ----------
def card(href, photo, name, line, num):
    return f'''<a class="card card--open span-4" href="{href}">
  <div class="frame frame--photo frame--portrait">{img(photo, "(max-width: 639px) 100vw, 33vw")}</div>
  <span class="card__num">{num}</span><h3>{name}</h3><p>{line}</p>
</a>'''


home = hero("Wedding and event planning, <em>designed and produced</em>",
            "4 services, from event design to day-of coordination. Each event starts with one consultation about your date and occasion.",
            "table", ("gallery.html", "See the gallery"), ("Design", "Planning", "Production"))
home += f'''
<section class="section" id="services" aria-labelledby="services-h">
  <div class="wrap">
    {head("services-h", "What we do", "Planning, design <em>and production</em> services")}
    <div class="grid cards-3">
      {card("services.html", "dining", "Event design", "Colors, florals, tables and lighting, drawn together before anything is ordered.", "01")}
      {card("services.html", "cake", "Planning", "Budget, timeline and vendors kept in one plan that you can read.", "02")}
      {card("services.html", "stage", "Production", "Setup, staging and lighting, then a run of show on the day.", "03")}
    </div>
  </div>
</section>
<section class="section" id="process" data-moment="photo-chapters" aria-labelledby="process-h">
  <div class="wrap mo-ph">
    <div class="mo-ph__head"><p class="eyebrow">How it works</p><h2 id="process-h">From consultation <em>to event day</em></h2><p>Three steps, in the order they happen.</p></div>
    <ol class="mo-ph__list">
      <li class="mo-ph__ch"><figure class="mo-ph__pic">{img("dessert", "(max-width: 639px) 240vw, 100vw", cls="")}</figure>
        <h3>Meet for a consultation</h3><p>You describe the occasion, guest count, date and budget. We ask what matters most.</p></li>
      <li class="mo-ph__ch"><figure class="mo-ph__pic">{img("altar", "(max-width: 639px) 240vw, 100vw", cls="")}</figure>
        <h3>Approve the design</h3><p>You see the colors, layout and vendors before they are booked.</p></li>
      <li class="mo-ph__ch"><figure class="mo-ph__pic">{img("hall", "(max-width: 639px) 240vw, 100vw", cls="")}</figure>
        <h3>Arrive to a finished room</h3><p>We handle setup, timing and vendors so you can be with your guests.</p></li>
    </ol>
  </div>
</section>'''
page("index.html", f"{NAME}: event planning and production",
     "Lola Luxe Experience plans, designs and produces events, starting with one consultation.",
     home, footer("Plan your event <em>with us</em>", "Start with a consultation about your date and occasion.", "terrace"), moment=True)

# ---------- About ----------
about = hero("An event planning <em>and production</em> company",
             "Lola Luxe Experience plans and produces events through 4 services, from design to the day itself.",
             "garden", ("services.html", "See our services"), ("One plan", "One lead", "One consultation to start"))
about += f'''
<section class="section ground-sage" id="approach" aria-labelledby="approach-h">
  <div class="wrap">
    {head("approach-h", "Our approach", "How we run <em>your event</em>")}
    <div class="grid grid--top fill">
      <ul class="rows span-6">
        <li><span class="rows__name">One written plan</span><p>Timeline, vendors and budget sit in one place, updated as choices are made.</p></li>
        <li><span class="rows__name">Design you approve</span><p>Colors, florals and layout are agreed with you before anything is ordered.</p></li>
        <li><span class="rows__name">A lead on the day</span><p>Vendors and setup report to us, so questions do not land on you or your guests.</p></li>
      </ul>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("hands", "(max-width: 639px) 100vw, 50vw")}</div>
    </div>
  </div>
</section>'''
page("about.html", f"About {NAME}",
     "How Lola Luxe Experience plans and runs events, from consultation to event day.",
     about, footer("Tell us about <em>your occasion</em>", "A consultation is where every event starts."))

# ---------- Services ----------
SERVICES = [
    ("design", "dining", "Event design", "A color palette, floral direction, table styling and lighting plan."),
    ("planning", "banquet", "Full planning", "Venue and vendor search, budget, timeline and guest layout."),
    ("coordination", "chairs", "Day-of coordination", "We take over your plan, confirm vendors and run the schedule."),
    ("production", "stage", "Production", "Staging, lighting, rentals, setup and breakdown."),
]
rows = "".join(
    f'<li data-peek-to="{k}" tabindex="0"><span class="rows__name">{n}</span><p>{d}</p></li>'
    for k, _, n, d in SERVICES)
peeks = "".join(
    img(p, "(max-width: 639px) 100vw, 50vw", extra=f'data-peek-for="{k}"' + ("" if i == 0 else " hidden"))
    for i, (k, p, _, _) in enumerate(SERVICES))
services = hero("Event services, <em>from design to production</em>",
                "Choose from 4 services: design, full planning, day-of coordination or production.",
                "cake", ("#offer", "Compare the services"), ("Pricing on request", "Consultation first"))
services += f'''
<section class="section" id="offer" aria-labelledby="offer-h">
  <div class="wrap">
    {head("offer-h", "The services", "Four <em>event</em> services", "Pricing is on request, after we know your date and scope.")}
    <div class="grid grid--top fill" data-peek>
      <ul class="rows span-6" data-assumed>{rows}</ul>
      <div class="frame frame--photo frame--fill span-6 start-7">{peeks}</div>
    </div>
  </div>
</section>'''
page("services.html", f"Services: {NAME}",
     "Event design, full planning, day-of coordination and production, with pricing on request.",
     services, footer("Ask for your <em>event quote</em>", "Pricing follows a consultation about date and scope."))


# ---------- Gallery ----------
def tiles(keys):
    return "".join(
        f'<figure class="span-4">{img(k, "(max-width: 639px) 100vw, 50vw", cls="")}</figure>'
        for k in keys)


gallery = hero("A gallery of event <em>tables and settings</em>",
               "12 photographs of tables, ceremonies, desserts and lighting to point at in your consultation.",
               "terrace", ("#settings", "See the settings"))
gallery += f'''
<section class="section" id="settings" aria-labelledby="settings-h">
  <div class="wrap">
    {head("settings-h", "Tables and ceremonies", "Event photos of <em>tables and ceremonies</em>")}
    <div class="grid wall fill">{tiles(["dining", "altar", "hall", "banquet", "chairs", "table"])}</div>
  </div>
</section>
<section class="section ground-inverse" id="details" aria-labelledby="details-h">
  <div class="wrap">
    {head("details-h", "Desserts and lighting", "Event photos of <em>cakes and lighting</em>")}
    <div class="grid wall fill">{tiles(["cake", "dessert", "garden", "lights", "stage", "hands"])}</div>
  </div>
</section>'''
page("gallery.html", f"Gallery: {NAME}",
     "Photographs of tables, ceremony settings, dessert displays and event lighting.",
     gallery, footer("Plan a setting <em>of your own</em>", "Bring the pictures you like to the consultation."))

# ---------- Inquire ----------
inquire = hero("Book an event <em>consultation</em>",
               "The inquiry form opens in HoneyBook. 4 details help: date, guest count, budget and pictures.",
               "hall", ("#prepare", "See what to bring"), ("Date", "Guest count", "Budget", "Pictures"))
inquire += f'''
<section class="section ground-sage" id="prepare" aria-labelledby="prepare-h">
  <div class="wrap">
    {head("prepare-h", "Before we meet", "Details to bring <em>to your consultation</em>")}
    <div class="grid grid--top fill">
      <ul class="rows span-6">
        <li><span class="rows__name">Date and place</span><p>Your date or season, and the venue if you have one.</p></li>
        <li><span class="rows__name">Guest count</span><p>A best guess is enough to start.</p></li>
        <li><span class="rows__name">Budget range</span><p>It shapes which vendors and designs we suggest.</p></li>
        <li><span class="rows__name">Pictures you like</span><p>A few images of colors, tables or rooms.</p></li>
      </ul>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("lights", "(max-width: 639px) 100vw, 50vw")}</div>
    </div>
  </div>
</section>'''
page("inquire.html", f"Inquire: {NAME}",
     "Send an inquiry to Lola Luxe Experience through HoneyBook and set up a consultation.",
     inquire, footer("Send your <em>event inquiry</em>", "The form opens in HoneyBook."))

# ---------- Christmas raffle for 2027 couples ----------
def field(name, label, error="", kind="text", required=True, auto="off", extra=""):
    req = "required" if required else ""
    err = f'aria-describedby="r-{name}-err"' if required else ""
    line = f'<p class="field__error" id="r-{name}-err" hidden>{error}</p>' if required else ""
    return (f'<div class="field"><label for="r-{name}">{label}</label>'
            f'<input id="r-{name}" name="{name}" type="{kind}" autocomplete="{auto}" {extra} {req} {err}>{line}</div>')


def yes_no(name, question):
    options = "".join(
        f'<label class="choice"><input type="radio" name="{name}" value="{v}" required aria-describedby="r-{name}-err"> {v}</label>'
        for v in ("Yes", "No"))
    return (f'<fieldset class="choices"><legend>{question}</legend>{options}'
            f'<p class="field__error" id="r-{name}-err" hidden>Choose yes or no.</p></fieldset>')


ENDPOINT = RAFFLE_FORM_ENDPOINT or "/raffle-entries"
FAILED = ("Not sent. Your answers are still here; try again." if RAFFLE_FORM_ENDPOINT
          else "The form is not open yet, so nothing was sent.")

raffle_form = (
    f'<form class="form" action="{ENDPOINT}" method="post" data-endpoint="{ENDPOINT}" '
    'data-sent="Your raffle form is in. Lola will review it and send your HoneyBook quote." '
    f'data-failed="{FAILED}" data-fix="Check the marked answers." novalidate>'
    + field("your_name", "Your full name", "Write your first and last name.", auto="name")
    + field("partner_name", "Your partner's full name", "Write your partner's first and last name.")
    + field("email", "Email", "Write an email address with an @.", kind="email", auto="email")
    + field("phone", "Phone number", "Write a number we can reach you on.", kind="tel", auto="tel")
    + field("wedding_date", "Wedding date in 2027", "Choose a date in 2027.", kind="date",
            extra='min="2027-01-01" max="2027-12-31"')
    + field("location", "Wedding location (city and state)", "Write the city and state.")
    + field("guest_count", "Estimated guest count", "Write the number of guests.", kind="number",
            extra='min="1" inputmode="numeric"')
    + field("venue_name", "Venue name, if you have one", required=False)
    + yes_no("venue_booked", "Is your venue booked?")
    + yes_no("wedding_planner", "Do you have a wedding planner?")
    + '<div class="field field--full"><label for="r-notes">Anything else we should know? (optional)</label>'
      '<textarea id="r-notes" name="notes"></textarea></div>'
    + f'<div class="btn-row"><button class="btn btn--primary" type="submit">Send our raffle form{ARROW}</button></div>'
      '<p class="form__status" role="status" data-form-status></p>'
      '</form>')

fill = button("primary", "Fill out the form", "#enter")
raffle = f'''<section class="hero hero--split" data-enter aria-labelledby="hero-h">
  <div class="wrap">
    <div class="hero-text grid hero-split">
      <div class="hero-copy span-5">
        <h1 id="hero-h">A Christmas event raffle for <em>2027 weddings</em></h1>
        <p class="t-lead">A Christmas raffle for couples marrying in 2027. The winners get their wedding setup free. Entry takes a paid ticket.</p>
        <div class="btn-row">{fill}{button("secondary", "See how it works", "#how")}</div>
        <ul class="hero-facts"><li>2027 weddings</li><li>Winner&rsquo;s setup free</li><li>Ticket becomes a deposit</li></ul>
      </div>
      <div class="hero-visual frame frame--photo span-6 start-7">{img("hands", "(max-width: 639px) 190vw, 80vw", eager=True)}</div>
    </div>
  </div>
</section>
<section class="section ground-sage" id="how" aria-labelledby="how-h">
  <div class="wrap">
    {head("how-h", "How it works", "Event raffle <em>steps</em>")}
    <div class="grid grid--top fill">
      <ul class="rows span-6">
        <li><span class="rows__name">Fill out the form</span><p>Tell us when and where you are getting married.</p></li>
        <li><span class="rows__name">Lola reviews it</span><p>Each form is approved before a ticket is offered.</p></li>
        <li><span class="rows__name">Get your HoneyBook quote</span><p>Lola sends it to approved couples.</p></li>
        <li><span class="rows__name">Pay to enter</span><p>Once you pay, you are in the raffle.</p></li>
        <li class="rows__aside"><span class="rows__name">Not drawn?</span><p>What you paid becomes a deposit toward your wedding with us.</p></li>
      </ul>
      <div class="frame frame--photo frame--fill span-6 start-7">{img("altar", "(max-width: 639px) 190vw, 50vw")}</div>
    </div>
  </div>
</section>
<section class="section form-section booking-form" style="--hm: 2" id="enter" aria-labelledby="enter-h">
  <div class="wrap">
    {head("enter-h", "Enter", "Event raffle <em>entry form</em>", "Sending the form is free and does not enter you yet.")}
    {raffle_form}
  </div>
</section>'''
page("raffle.html", f"2027 wedding raffle: {NAME}",
     "A Christmas raffle for couples marrying in 2027: send the form, get approved, pay your HoneyBook quote to enter.",
     raffle, footer("Ask us about <em>your wedding</em>", "A consultation covers your date, venue and plans."), bar=fill)

# ---------- Photograph credits (the list lives in credits-list.html) ----------
credits = f'''<section class="section" id="credits" aria-labelledby="credits-h" style="height:auto">
  <div class="wrap" style="height:auto">
    <div class="section-head"><h1 id="credits-h">Photograph credits</h1></div>
    {(ROOT / "credits-list.html").read_text()}
  </div>
</section>'''
page("credits.html", f"Photograph credits: {NAME}",
     "Photographers, licences and source pages of the photographs on this website.",
     credits, footer("Plan your event <em>with us</em>", "Start with a consultation about your date and occasion."))
print("built 7 pages")
