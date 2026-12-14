# Brave Mind Body — site

The shared website of Maud Verney and Mamoun Bennani, massage therapists at Studio 101-A,
350 boulevard Saint-Joseph E, Montréal.

- **Words** (French and English): `content.py` (home page, booking links, prices) and `pages.py`
  (treatment pages, Approche, questions and blog articles). To add a blog article, copy one in `POSTS`.
- **Look**: `src/style.css`. **Photos**: `src/img/`.
- **Build**: `python3 build.py` writes two copies:
  - `docs/` — the preview on GitHub Pages (https://mamounbennani-dev.github.io/bravemindbody-site/), hidden from Google.
  - `dist/` — the live site for Cloudflare at www.bravemindbody.com, with sitemap, robots.txt and 404 page.

## Live on bravemindbody.com (since 14 Dec 2026)

- The domain is still registered at Wix (Maud's account), but its nameservers point to Cloudflare
  (ishaan / magdalena.ns.cloudflare.com). DNS, including the Google Workspace email records (MX, SPF,
  verifications), is managed in Cloudflare.
- The Cloudflare Worker `bravemindbody-site` deploys automatically on every push to `main`
  (it serves `dist/`, so run `python3 build.py` and commit before pushing).
- `worker/index.js` sends bravemindbody.com to www, en./fr. (old Wix subdomains) to the right language,
  and old Wix pages (/contact, /services-9, …) to the right place on the new site.
