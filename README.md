# Lola Luxe Experience

Website for Lola Luxe Experience, an event and production company. Plain static HTML.

## Edit and preview

Page text, links and photos live in `build.py`; brand colors and page styles in `site.css`.

```bash
python3 build.py
```

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Don't hand-edit the built pages: a rebuild overwrites them.

## Before launch

- Set `HONEYBOOK_URL` in `build.py` to the real inquiry link (it points at honeybook.com for now).
- Replace the stand-in photographs in `assets/img/` with LLX photos, then update `credits-list.html` and rebuild.
- Confirm the service names, descriptions and process wording; they were drafted without company details.
- Set `INSTAGRAM_URL` and `TIKTOK_URL` in `build.py` to the company profiles.
- Add the logo, domain and contact details.
