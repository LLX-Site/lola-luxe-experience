# Working on the Lola Lux Experience site

Plain static site. Page text, links and photos live in `build.py`, styles in `site.css`.
Run `python3 build.py` after every change, then serve with `python3 -m http.server 8000`.
Never hand-edit the built `.html` pages, because the next build overwrites them.

## QA after every update (required)

You are the developer and the QA. Before you commit, open a PR, merge, or say a change is done:

1. Rebuild with `python3 build.py`.
2. Open **every page**: index, about, services, portfolio, inquiry, christmas-gift, christmas-gift-terms and credits.
   Check each one at **desktop (1440 and 1600 wide), tablet (768) and phone (375)**. QA the whole site, not only the page you changed:
   section heights are shared, so a change on one page can break another.
3. Run `tools/qa-check.js` on each page at each width. It flags content that spills out of its section,
   empty gaps under headings, sideways scrolling and broken images. Fix everything it reports.
4. Look at screenshots too. Scroll through each page. On the Inquiry page, scroll to the end of the HoneyBook form
   and check that it doesn't run into the footer. Check that the phone action bar doesn't cover anything important.
5. Click through the main buttons and check where they go (see below).
6. Say what you checked and at which widths when you report back. If you couldn't check something, say so.

## Layout pitfalls already hit

- Every `main > section` is a fixed one or two screens tall (`--h`). Content that can be taller (a form, a long list
  or a gallery) must let its section grow (`height:auto` on the section and its `.wrap`). Otherwise it spills over
  the next section, or leaves a big empty band when it is shorter than the section.
- Phones (767px and narrower) let every section grow; see the phone rule in `site.css`.
- `.checks li` is a two-column grid. Wrap the item text in a `<span>`, or words like "Large-scale" break onto their own line.

## Inquiry and calls to action

- Every inquiry button says "Start your inquiry" and goes to `inquiry.html#inquire`.
  "Begin your experience" is used once, in the home hero.
- Christmas Gift buttons say "Apply for the Christmas Gift" and go to `christmas-gift.html#apply`.
- The HoneyBook widget link can't be shown in a frame on another site (HoneyBook sends `X-Frame-Options: SAMEORIGIN`).
  The Inquiry page uses HoneyBook's own embed script instead (`HONEYBOOK_EMBED` in `build.py`).
- Don't submit the live HoneyBook form while testing. It sends Lola a real lead.

## Portfolio photo viewer

- Every portfolio photo is a `.pf-open` button. `assets/lightbox.js` (loaded only on pages that have one) opens it large,
  with previous/next arrows, arrow keys, swipe on phones, and Escape, a click outside or the close button to close.
- QA it: open a photo, step forward and back (including wrapping from the last photo to the first), then close it.
  Do this at desktop and phone widths.
- The browser may keep old CSS/JS while you test locally. Hard-reload before trusting what you see.

## Launch settings and SEO

- The launch settings are at the top of `build.py`: `SITE_URL`, `EMAIL`, `PHONE`, `TIKTOK_URL` and `AREA_SERVED`.
  Set them and rebuild. `SITE_URL` turns on canonical links, full addresses for link previews, the business
  details' links and `sitemap.xml`. Empty settings are left out of the pages.
- Page titles and descriptions are the arguments of each `page(...)` call. Keep titles to about 60 characters
  and descriptions to about 155, and name the service and the area (Washington, DC, Maryland, Virginia).
- The business details Google reads (`BUSINESS`) and the Christmas Gift FAQ (`FAQ_SCHEMA`) are schema.org
  JSON in `build.py`. The credits and 404 pages are `noindex`.
- Photos are WebP. Lola's have descriptive file names (`FILES` in `build.py`). Give a new photo a descriptive name too.
- `404.html` uses `<base href="/">` so it works at any address Vercel shows it for.
