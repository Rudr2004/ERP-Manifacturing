# Deploying DATUM at solulab.com/datum/manufacturing

## 1. Build

```bash
python .claude/serve.py 5500          # local preview server (needed for the brochure PDF)
python .claude/site_build.py          # shared header/footer, canonical URLs, sitemap
python .claude/build_brochure.py      # brochure PDF with production links
python .claude/build_prod.py          # writes dist/ with every path under /datum/manufacturing
python .claude/serve_prod.py 5600     # optional: test the build at http://localhost:5600/datum/manufacturing/
```

All addresses come from `.claude/deploy.json`:

```json
{ "production_origin": "https://www.solulab.com", "base_path": "/datum/manufacturing",
  "preview_origin": "https://erpmanifacturing.vercel.app", "live": "preview" }
```

- `live: "preview"`: the site Vercel serves today (the repository root) uses the preview address in canonical tags, social links, the sitemap and brochure links, so nothing points at a page that does not exist yet.
- `dist/` is always built for `production_origin` + `base_path`.
- **On launch day:** set `live` to `"production"`, rebuild (`site_build.py`, `build_og.py`, `build_brochure.py`, `build_prod.py`), deploy `dist/`, and put `deploy/preview-redirect/` on the preview project so old links forward page by page.

To change the domain or path, edit that file and run the build steps again. No page needs editing. Social images are regenerated with `python .claude/build_og.py` (needs the local server on port 5500).

## 2. Host (choose one)

**A. Vercel behind solulab.com (recommended if solulab.com can proxy a path)**
1. Deploy `dist/` as its own Vercel project. `dist/vercel.json` has clean URLs, security headers and every legacy redirect.
2. On solulab.com, proxy `/datum/manufacturing/*` to that project. Use a reverse proxy rule on the web server or CDN; WordPress hosts usually do this in Nginx or Cloudflare.

**B. Static files on the solulab.com server (Apache)**
1. Upload `dist/datum/manufacturing/` to the matching folder on the server.
2. The `.htaccess` file in that folder provides clean URLs, the 404 page and legacy redirects.

## 3. Retire the preview domain at launch

`deploy/preview-redirect/` contains a `vercel.json` that permanently redirects every page on `erpmanifacturing.vercel.app` to its production equivalent, with UTM parameters kept. Deploy that folder to the existing preview project once production is live. No outdated copy then stays reachable.

## 4. Before go-live

- `assets/config.js`:
  - `bookingCalendarUrl`: the sales team's Calendly, HubSpot Meetings or Cal.com link.
  - `ga4Id` and `clarityId`.
  - The Web3Forms key is already set. It is a public form key, not a secret.
- In GA4, define internal traffic for `traffic_type = internal`. Team members visit any page once with `?internal=1` to mark their browser.
- Submit `https://www.solulab.com/datum/manufacturing/sitemap.xml` in Google Search Console.
