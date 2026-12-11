# Lola Lux Experience

Website for Lola Lux Experience LLC, a luxury event design and floral artistry studio. Plain static HTML.
The page copy comes from Lola's "Lola Lux Experience Website" doc.

## Edit and preview

Page text, links and photos live in `build.py`; brand colors and page styles in `site.css`.
The Christmas Gift's official terms live in `christmas-gift-terms.md`.

```bash
python3 build.py
```

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Don't hand-edit the built pages: a rebuild overwrites them.

## Pages

Home, About LLX, Services, Portfolio, Inquiry (the HoneyBook form, embedded; every "Start your inquiry" button goes to it), The Ultimate Christmas Gift
(with its application) and its official terms.

## Before launch

- The home hero (`llx-first-dance-*.jpg`) and the About portrait (`photo-llx-lola-*.jpg`) are Lola's own photographs.
  Replace the other stand-in photographs in `assets/img/` with LLX event photographs, then update
  `credits-list.html` and rebuild. The Portfolio page uses only her photographs (`photo-llx-pf*`).
- Fill in the launch settings at the top of `build.py` (`SITE_URL`, `EMAIL`, `PHONE`, `TIKTOK_URL`) and rebuild.
- Christmas Gift: applications post to `api/christmas-gift.mjs` (a Vercel function), which emails each one to Lola
  and a confirmation to the couple through Resend. Set `RESEND_API_KEY`, `GIFT_TO_EMAIL` and `GIFT_FROM_EMAIL`
  in Vercel's environment variables and redeploy, or applications are not received.
  Have an attorney review the paid-entry raffle and the official terms before the campaign opens
  on December 20, 2026 (section 22 still says "proposed paid-entry structure").
- Add the logo, domain and contact details.
