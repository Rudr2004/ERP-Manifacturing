# DATUM site — conversion redesign brief (shared by all page workers)

The site is a static marketing site for **DATUM**, an AI-powered manufacturing ERP built and delivered by **SoluLab**.
Folder: `D:\Salses\Sales-2`. Each page is one self-contained HTML file with its own inline `<style>` and `<script>`.
A pre-launch conversion audit asked for: fewer decisions, one clear CTA, no development-stage wording, shorter copy,
more product visuals, progressive disclosure, and a single booking journey. Apply that to your assigned pages.

## Hard rules
1. **Edit only your assigned files.** Never edit text between `<!-- SITE:HEAD -->…<!-- /SITE:HEAD -->`,
   `<!-- SITE:HEADER -->…<!-- /SITE:HEADER -->` or `<!-- SITE:FOOTER -->…<!-- /SITE:FOOTER -->`, nor anything in
   `assets/`, `vercel.json`, `.claude/` or other pages. The shared header, breadcrumbs, footer and mobile booking bar
   are generated; leave them alone.
2. **Keep the approved look.** Colours: navy `#14233C` (and its `--navy-2/-3` shades), red `#C52242`, pink `#FF8FA5`
   accents, greys; font Inter. **No green anywhere.** Reuse the page's existing CSS classes and variables; add CSS to the
   page's own `<style>` only.
3. **Do not invent facts.** No new client names, logos, metrics, certifications, integrations, prices or timelines.
   You may cut, shorten, regroup and rephrase existing content. Soften absolute claims ("guarantee", "100%", "never",
   "always") into accurate wording.
4. **No development-stage wording** in visible text, `alt`/`aria` text, HTML comments or JS strings shown to users:
   remove "coming soon", "being produced", "placeholder", "illustrative", "fictional", "mock", "composite",
   "representative", "sample data", "once published", "future case studies" and similar. Where demonstration data is
   shown, label it once, professionally: "Demonstration data" (or "Product tour using demonstration data"). Never present
   demonstration data or target ranges as achieved client results; call targets "typical target ranges".
   Also delete HTML comments such as `<!-- VIDEO PLACEHOLDER … -->`.
5. **One booking journey.** Delete the page's booking form section (`<section class="book" …>` with ids like `book`,
   `ask`, `pack`) and all JS that served it (`submitBooking`, `b-*` field ids, snapshot/`snap` builders, mailto
   builders, toast calls that only it used). Replace it with this band (same place, keep `id="book"` so old `#book`
   anchors still land there):

```html
<section class="cta-band" id="book"><div class="cb-in">
  <div><span class="cb-eyebrow">EYEBROW</span><h2>PAGE-SPECIFIC HEADLINE (one line, benefit-led)</h2>
  <p>A 30-minute session with a manufacturing specialist, focused on your industry, plants and challenges.</p></div>
  <div class="cb-act"><a class="cb-btn" href="/book-a-demo?from=KEY" data-track="cta_band">Book a Demo <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
  <ul><li><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4 10-10"/></svg>No obligation</li><li><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4 10-10"/></svg>30 minutes</li><li><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4 10-10"/></svg>Manufacturing specialist</li></ul></div>
</div></section>
```
   `KEY` = the page key given in your assignment. The booking page reads these URL parameters and pre-fills the form:
   `from`, `segment` (auto|machinery|metal|plastics|electronics|food|chem), `role` (ceo|cfo|coo|plant|supply|quality|cio),
   `challenge` (margin|delays|shortages|inventory|downtime|quality|visibility) and `ctx` (a short plain-text summary,
   max 300 characters, e.g. an ROI result or a readiness score, shown to the visitor as "Attached to your request").
   Where the page knows the visitor's selection (selected segment/role/challenge tab, calculator result, quiz score),
   update the band button's `href` (and any other "Book a Demo" link on the page) in JS with those parameters.
6. **CTA rules.** At most one primary button per section; many sections need none. The only primary label is
   **"Book a Demo"** and it always goes to `/book-a-demo?from=KEY…`. Never two equal buttons side by side: turn
   secondary actions into quiet text links (e.g. `<a class="tlink" href="…">See use cases →</a>` styled as red text,
   600 weight, no background). On interactive tools the tool's own action comes first and the booking CTA only after a
   result is shown. Remove anchors/buttons that point to the deleted form (e.g. `href="#ask"`, `#pack`) or retarget them
   to `/book-a-demo?from=KEY`. Old page-level sticky booking bars are already gone; don't add new ones.
7. **Videos.** Delete `<section class="vid" …>` blocks plus their `vid-*` CSS and the video modal JS on your pages
   unless your assignment says to keep one.
8. **Page purpose at a glance.** The hero has a unique `h1` and a one- or two-line sentence saying what the page helps
   the visitor do. Cut hero copy and secondary hero buttons. Shorten copy across the page by roughly 30–50%:
   paragraphs ≤ 3 lines, summaries first, details on demand.
9. **Progressive disclosure.** Move long matrices, methodology, deep technical detail and long lists into
   `<details class="more"><summary>Title</summary><div class="more-in">…</div></details>` (styled in `/assets/site.css`).
10. **Icons.** Replace emoji/pictographic characters used as icons (🏭 ⚙️ 📦 ✅ 💰 etc., also ✧ used as an icon) with inline
   SVG line icons: `<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">…paths…</svg>` (stroke=currentColor, no fill).
   A ready path set lives in the `ICONS` dict in `.claude/site_build.py` (read-only for you). Plain ✓/→/× text glyphs in
   lists and buttons are fine.
11. **Real product screenshots** (from the DATUM walkthrough video, 1600×900 WebP) are available — use them where they
   show the feature being discussed:
   - `/assets/img/product/operations-overview.webp` — Operations overview: margin at risk, orders at risk, slow-moving stock, shipped-not-invoiced, contribution margin by product family, priority alerts, AI executive briefing, plants today
   - `/assets/img/product/margin-forecast.webp` — Finance · Castings margin forecast: planned vs forecast profit, what drove the gap, scrap rate trend, work-order cost variance, "why margin dropped" AI explanation
   - `/assets/img/product/orders-at-risk.webp` — Orders at risk: order list by due-date risk, promised vs predicted ship date, readiness check (capacity, material, PO, inspection)
   - `/assets/img/product/cash-working-capital.webp` — Cash and working capital: 30-day cash position, slow-moving stock with reorder-point suggestions, shipped-not-invoiced
   - `/assets/img/product/ai-insights.webp` — AI insights: daily briefing, actions approved since 07:30, items still open
   - `/assets/img/product/ask-datum.webp` — Ask DATUM assistant answering "Which customers are exposed if line C2 stops tomorrow?" with sources behind each answer
   Markup:
```html
<div class="shot"><div class="shot-bar"><i></i><i></i><i></i><span>DATUM · Operations overview</span></div>
<img src="/assets/img/product/operations-overview.webp" alt="DATUM operations overview dashboard" width="1600" height="900" loading="lazy"></div>
```
12. **Deep links** that already exist (`?segment=` / `#auto`, `?role=`, `?challenge=`) must keep working, including when
   the hash changes while the visitor is already on the page (`hashchange`).
13. **Quality.** All links are root-relative clean URLs (`/product`, `/industries#auto`, `/book-a-demo?from=…`). No horizontal
   scroll at 375px wide; buttons/touch targets ≥ 44px tall; keyboard-accessible controls; no console errors.
   Before finishing, check every inline script parses: extract each `<script>` body and run `node --check` on it, and
   grep your files for the banned words in rule 4 and for ids your JS still references but the HTML no longer has.
   A local server already runs at http://localhost:5500 (clean URLs work, e.g. http://localhost:5500/roi-calculator);
   do not start or stop servers. You can fetch pages with `curl -s`.
14. Finish with a short report: what changed per page, anything you could not do, and anything that needs SoluLab
   input (facts to verify, assets to supply).
