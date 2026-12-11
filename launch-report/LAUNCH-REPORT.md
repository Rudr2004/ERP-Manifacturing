# DATUM Manufacturing ERP: pre-launch report

Internal document for SoluLab marketing, sales and product leads. Not deployed.

Companion files in this folder:
- `qa-report.md`: every automated check, with pass/fail.
- `claims-for-approval.md`: every claim that needs sign-off.
- `screenshots/`: before and after images.
- `lighthouse/`: full performance reports.
- Deployment steps are in `deploy/README.md`.

**Status key:**
- **Done**: implemented and tested.
- **Ready, needs input**: built and tested, but waits on a SoluLab account, key or approval to go live.
- **Dependency**: cannot be completed without SoluLab material; nothing was fabricated in its place.

## Deployed URL

Not deployed yet. Deployment and DNS are SoluLab decisions, and nothing has been pushed. The production build is ready in `dist/` for `https://www.solulab.com/datum/manufacturing/`. The current preview (`erpmanifacturing.vercel.app`) is unchanged until the next push.

## Checklist: 20 requirements

| # | Requirement | Status | What was done / what is needed |
|---|---|---|---|
| 1 | Production URLs and legacy redirects | **Done** (tested locally) | One config file (`.claude/deploy.json`) sets the domain and base path. Canonical tags, Open Graph URLs, sitemap, robots and brochure links all use `https://www.solulab.com/datum/manufacturing`. `build_prod.py` writes `dist/`, prefixing every link with the base path and including `vercel.json` and `.htaccess` with all legacy redirects. UTM parameters survive every redirect. A preview-domain redirect retires the old Vercel URL at launch. 15 redirect cases tested; live verification needed after deploy. |
| 2 | Remove unfinished and development content | **Done** | Full scan: no placeholders, coming-soon text, developer notes or empty video containers. The internal `pages.html` index and the review-pack PDF are excluded from deployment and redirect to the homepage. "Demonstration" labels were removed earlier at your request. Blueprint figures stay labelled "Typical target ranges", not results. |
| 3 | Meeting booking | **Ready, needs input** | Every Book a Demo CTA goes to one page with three required fields. Industry, role, challenge, campaign and landing page carry through automatically. Error states, offline message, duplicate protection (same email within 24 h) and a silent spam trap are in place. The page never says "booked" unless the calendar confirms a created booking (Calendly, HubSpot Meetings and Cal.com events supported), and the visitor's timezone is passed to the calendar. **Needs:** the sales calendar link in `bookingCalendarUrl` (which handles availability, invites and confirmations) and the CRM connection. Requests currently arrive by email through Web3Forms. |
| 4 | Product screenshots | **Done for available material** | All screenshots are real frames from the DATUM walkthrough, cleaned of overlays and cropped (earlier round). A new panel on the product page separates **standard**, **configured** and **needs your data or connections** capabilities. **Dependency:** more genuine screens (e.g. production, quality, maintenance) if you want more than the six current views. |
| 5 | Videos | **Partly done** | Added English captions to both videos, generated from the actual voiceover and proof-read; they show by default. Playback, controls, fullscreen and audio verified in Chrome. 1-minute overview (61 s) and 5-minute walkthrough (5:00) are in place. **Dependencies:** a landscape 60–90 s homepage cut (the current overview is vertical), a 5–7 min extended walkthrough if 5:00 is too short, a 3-minute executive cut, and confirmation that the voice is ElevenLabs (it sounds natural, but this could not be verified from the file). |
| 6 | Validate claims | **Done (review list ready)** | Firm security commitments softened (backups, DR, encryption at rest, ISO wording). No certifications are claimed. `claims-for-approval.md` lists every product, commercial, security and statistics claim for sign-off. |
| 7 | Functional QA | **Done (177/177 checks passed)** | See `qa-report.md`: links, redirects, booking states, deep links, ROI boundaries, readiness, interactive demo, navigation, email chooser, mobile menus, video playback. All 16 pages swept in Chrome, Edge, Firefox, Safari (WebKit), iPad, iPhone 13 and Pixel 7. Bugs found and fixed during QA include a missing logo in the production build, a booking script error and an ID clash in the interactive demo. Real iOS Safari and Android hardware should get a final manual pass after deploy. |
| 8 | Credibility and social proof | **Partly done / Dependency** | The Clutch rating is now a clickable badge to SoluLab's Clutch profile. **Dependencies (sections intentionally omitted):** approved customer logos, 2–3 approved case studies, verified testimonials with measurable outcomes, and confirmation of 4.9/5, 55 reviews, 11+ years, 250+ and 500+. |
| 9 | One dominant CTA per section | **Done** | Audited all 16 pages at desktop size. No section has more than one primary (red) button; navy elements are navigation tabs or content cards. Book a Demo styling is consistent. |
| 10 | Personalised campaign URLs | **Done** | Friendly aliases work on top of the existing keys, for example: `/industries#automotive`, `#food-beverage`, `/roles#cfo`, `#plant-head`, `#supply-chain`, `/challenges#inventory`, `#late-deliveries`, `/use-cases#margin`, `#oee`, `#traceability`, `/interactive-demo#automotive`, `#cash`, `#quality`. Choices are remembered for the visit and pre-fill the booking form (tested end to end). |
| 11 | Navigation | **Done** | Current section highlighted, breadcrumbs on every internal page, logo returns home, one unique H1 per page (a duplicate H1 in the ROI print template was fixed), a `<main>` landmark on every page, and the mobile menu tested. |
| 12 | Interactive demo | **Done** | Opens straight into a working workspace with no form. Industry, role and challenge change data and alerts. All 7 modules render, the assistant answers, and the guided tour runs. The booking CTA follows the value section. Start/complete events are tracked. |
| 13 | Meeting value proposition | **Done** | Booking page leads with "Discover where your manufacturing business is losing money.", the four agenda points and "30 minutes. No obligation. Personalised to your business." All 14 page CTA bands carry the same message. **Needs:** sales confirmation that every session can deliver all four points. |
| 14 | Visual differentiation between pages | **Partly done** | Each page already has a distinct interactive centrepiece (role switcher, segment matrix, problem diagnostic, use-case gallery, workspace, ROI dashboard, step-by-step questionnaire, integration map, trust centre, accordion FAQs). Industrial line-art backdrops were added earlier. **Dependency:** licensed manufacturing photography for the industries page. A larger per-page redesign was not started, per "no complete redesign". |
| 15 | ROI and readiness | **Done** | Formulas reviewed. Fixed a double count: scrap savings are now removed from margin recovery. One-time cash release is kept separate from annual savings. USD/AED conversion verified both ways, and empty, negative, zero and overflow inputs tested. Readiness results show without a form, and context passes to booking. **Note:** the downloadable ROI report buttons were removed at your earlier request; Ctrl+P still produces the formatted report. Re-adding a download button is a one-line change if wanted. |
| 16 | Pricing clarity | **Done (no ranges)** | Three engagement models, one-time vs recurring costs and the first-consultation outcome were already in place. **Dependency:** indicative investment ranges, only if SoluLab approves them. |
| 17 | Brochure | **Done** | Rebuilt with the clean screenshots, the DATUM logo, softened claims and production links (9 links checked; no preview or localhost links). 8 pages, 2.7 MB (fine for email and WhatsApp). Rebuild any time with `python .claude/build_brochure.py`. |
| 18 | Performance | **Partly done** | Google Fonts made non-blocking, config script deferred, hero images prioritised, brochure images lazy-loaded. Final lab run: **LCP within 2.5 s and CLS within 0.1 on every page tested, mobile and desktop** (homepage mobile LCP improved from 2.85 s to 1.49 s); Best Practices and SEO score 100; Accessibility 98–99. **Not yet met:** mobile Total Blocking Time is still high on the homepage, product, ROI calculator and interactive demo, and these lab readings swing widely from run to run. TBT is only a stand-in for INP, so INP must be confirmed with field data after launch, and those pages need a further optimisation pass if it is over 200 ms. Reports are in `lighthouse/`. |
| 19 | Conversion tracking | **Ready, needs input** | Events: landing context and UTMs, CTA clicks, industry/role/challenge selection, video start/complete/chapter, interactive demo start/complete, ROI used and currency, assessment start/complete, brochure clicks, email clicks, booking view/start/abandon/error/duplicate/submitted/booked. Every booking email carries the campaign, landing page and source page for CRM matching. Bots, headless scanners and link previewers are excluded; team members mark their browser with `?internal=1`. **Needs:** GA4 and Clarity IDs in `config.js`, and the CRM field mapping. |
| 20 | Privacy, security, accessibility | **Done / needs legal review** | Cookie consent banner: no analytics load until the visitor accepts, with a "Cookie settings" link in the footer. It appears only once analytics IDs are set. Booking form masked from session recordings; no names or emails are sent to analytics. Privacy policy and contact links checked. No secrets in the code (the Web3Forms key is a public form key by design). Accessibility fixes: contrast of secondary text, label mismatches, `<main>` landmarks, heading uniqueness. Lighthouse accessibility scores 93–98. **Needs:** legal to confirm the banner wording against SoluLab's cookie policy. |

## Page-by-page changes (this pass)

| Page | Changes |
|---|---|
| All pages | Production canonical and OG URLs; non-blocking fonts; deferred config; `<main>` landmark; new CTA-band message; consent and tracking layer; email chooser; contrast fix |
| Home | Clickable Clutch badge; captions on both videos; homepage CTA heading |
| Book a demo | New value proposition; duplicate guard; honest no-key fallback; calendar confirmation for three providers; timezone; abandonment tracking; recording mask; fixed script error |
| Product | Standard / configured / data-dependent capability panel; prioritised hero image |
| Industries, roles, challenges | Friendly deep-link aliases; choices remembered for booking; tracking |
| Use cases | Friendly deep links (`#margin`, `#oee`…) open the matching card |
| Interactive demo | Module and industry deep links; captions; start/complete tracking; ID clash fix |
| ROI calculator | Margin/scrap double count removed; methodology note; single H1 |
| Readiness | Start/complete tracking |
| Security, roles, brochure | Claims softened (see claims list) |
| Brochure PDF | Regenerated with production links |

## Outstanding dependencies (need SoluLab input or approval)

1. **Calendar:** booking link (Calendly, HubSpot Meetings or Cal.com) for `bookingCalendarUrl`.
2. **CRM:** which CRM, and whether to post bookings directly (HubSpot form or API) instead of by email.
3. **Analytics:** GA4 measurement ID, Clarity project ID, and the GA4 internal-traffic filter.
4. **Hosting:** proxy from solulab.com, or a static upload with Apache, plus a launch date for retiring the preview domain.
5. **Social proof:** approved customer logos, 2–3 case studies, testimonials with permission, and confirmed company statistics.
6. **Videos:**
   - a landscape 60–90 s overview;
   - an optional 3-minute executive cut;
   - confirmation that the voiceover is ElevenLabs;
   - review of the two restored caption words.
7. **Product screens:** more genuine module screens if wanted.
8. **Photography:** licensed manufacturing photography for the industries page.
9. **Pricing:** indicative ranges, if approved.
10. **Claims sign-off:** every row in `claims-for-approval.md`.
11. **Legal:** consent banner wording and privacy policy coverage for analytics.
12. **ROI download:** confirm whether to bring back the "Download PDF report" button (removed earlier at your request).
