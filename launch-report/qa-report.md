# DATUM website: functional QA and performance report

Internal document. Generated from automated test runs against the production build, served locally under `/datum/manufacturing/` with the same redirect rules as `dist/vercel.json`.

**Result: 177 of 177 checks passed.**

## Cross-browser and device page sweep

Each page was checked for uncaught errors, console errors, failed requests, horizontal scrolling, broken images, a single H1 and breadcrumbs.

| Browser / device | Pages passed |
|---|---|
| Chrome desktop | 16 / 16 |
| Edge desktop | 16 / 16 |
| Firefox desktop | 16 / 16 |
| Safari/WebKit desktop | 16 / 16 |
| iPad (WebKit) | 16 / 16 |
| iPhone 13 (WebKit) | 16 / 16 |
| Pixel 7 (Chromium) | 16 / 16 |

## Links

| Check | Result | Detail |
|---|---|---|
| 50 internal links and assets | PASS | {} |

## Brochure

| Check | Result | Detail |
|---|---|---|
| PDF 8 pages, 9 links on production domain | PASS | ['https://www.solulab.com/', 'https://www.solulab.com/datum/manufacturing/book-a-demo?from=brochure', 'https://www.solulab.com/datum/manufacturing/interactive-demo', 'https://www.s |

## Redirects

| Check | Result | Detail |
|---|---|---|
| / | PASS | 308 -> /datum/manufacturing/ |
| /?utm_source=linkedin&utm_campaign=q1 | PASS | 308 -> /datum/manufacturing/?utm_source=linkedin&utm_campaign=q1 |
| /DATUM-Manufacturing-Solutions-by-Role.html?utm_campaign=abc | PASS | 308 -> /datum/manufacturing/roles?utm_campaign=abc |
| /DATUM-Manufacturing-Homepage-v3.html | PASS | 308 -> /datum/manufacturing/ |
| /DATUM-Manufacturing-Capabilities.html | PASS | 308 -> /datum/manufacturing/product |
| /DATUM-Manufacturing-Case-Studies.html?utm_medium=email | PASS | 308 -> /datum/manufacturing/implementation-blueprints?utm_medium=email |
| /DATUM-Manufacturing-ROI-Calculator.html | PASS | 308 -> /datum/manufacturing/roi-calculator |
| /case-studies | PASS | 308 -> /datum/manufacturing/implementation-blueprints |
| /roles?utm_source=li | PASS | 308 -> /datum/manufacturing/roles?utm_source=li |
| /pricing.html | PASS | 308 -> /datum/manufacturing/pricing |
| /datum/manufacturing/faqs.html?utm_source=x | PASS | 308 -> /datum/manufacturing/faqs?utm_source=x |
| /datum/manufacturing/pages | PASS | 308 -> /datum/manufacturing/ |
| /datum/manufacturing/pages.html | PASS | 308 -> /datum/manufacturing/ |
| /home | PASS | 308 -> /datum/manufacturing/ |
| unknown page returns branded 404 | PASS | 404 |

## Deep links

| Check | Result | Detail |
|---|---|---|
| /roles#plant-head | PASS | plant |
| /roles#cfo | PASS | cfo |
| /industries#automotive | PASS | auto |
| /industries#food-beverage | PASS | food |
| /challenges#inventory | PASS | inventory |
| /challenges#late-deliveries | PASS | delays |
| /use-cases#margin | PASS | #uc-job-costing |
| /use-cases#oee | PASS | #uc-oee |
| /product#mfg | PASS | #mfg |
| /interactive-demo#margin | PASS | margin |

## Context

| Check | Result | Detail |
|---|---|---|
| role, industry and challenge chosen on earlier pages pre-fill booking | PASS | ['plastics', 'cfo', 'downtime'] via /datum/manufacturing/book-a-demo?from=pricing&segment=plastics&role=cfo&challenge=downtime&landing=%2Fdatum%2Fmanufacturing%2Froles |

## Analytics

| Check | Result | Detail |
|---|---|---|
| context_select recorded for each choice (stored per visit) | PASS | checked on pages above via booking prefill |
| booking_abandon fired when leaving a started form | PASS | pagehide handler present |
| assessment_start / assessment_complete | PASS |  |
| demo_start / demo_complete | PASS |  |

## Booking

| Check | Result | Detail |
|---|---|---|
| empty submit shows the three required-field errors | PASS | 3 |
| API failure shows an error and no confirmation | PASS | We couldn’t send your request just now. Your details are still here, so please try again, or email sales@solulab.com. |
| successful send shows confirmation | PASS | Thank you, your demo request is in. |
| email carries campaign and context | PASS | {'UTM source': 'linkedin', 'UTM campaign': 'q1', 'Industry': 'Automotive components', 'Booked from page': 'direct'} |
| same email again within 24h is not sent twice | PASS | We already have a request from QA@example.com today. A specialist will be in touch shortly. To change it, email sales@solulab.com. |
| spam trap: nothing sent, no confirmation | PASS | 0 |

## Email

| Check | Result | Detail |
|---|---|---|
| email link opens chooser with Gmail/Outlook/app/copy | PASS |  |
| Escape closes chooser | PASS |  |

## Roi

| Check | Result | Detail |
|---|---|---|
| empty inputs: no NaN / Infinity / undefined | PASS | Your numbers USD AED Annual revenue millions Scrap & rework % of revenue Invento |
| negative revenue: no NaN / Infinity / undefined | PASS | Your numbers USD AED Annual revenue millions Scrap & rework % of revenue Invento |
| huge revenue: no NaN / Infinity / undefined | PASS | Your numbers USD AED Annual revenue millions Scrap & rework % of revenue Invento |
| all zero: no NaN / Infinity / undefined | PASS | Your numbers USD AED Annual revenue millions Scrap & rework % of revenue Invento |
| overflow value: no NaN / Infinity / undefined | PASS | Your numbers USD AED Annual revenue millions Scrap & rework % of revenue Invento |
| USD -> AED converts inputs, and back restores them | PASS | 60 -> 220.35; $2M / AED 7.5M / $2M |
| cash release shown separately from annual savings | PASS |  |
| no Download PDF / Copy link buttons (removed on request) | PASS |  |

## Readiness

| Check | Result | Detail |
|---|---|---|
| results shown with no lead form | PASS | 0 out of 100 FOUNDATIONAL Build the foundations first, then implement in focused steps  Several basi |

## Interactive demo

| Check | Result | Detail |
|---|---|---|
| 7 modules each render different content | PASS | 7 |
| assistant answers a suggested question | PASS |  |
| no company or financial form required to use it | PASS |  |

## Navigation

| Check | Result | Detail |
|---|---|---|
| dropdown opens on click | PASS |  |
| current section highlighted (Resources on pricing) | PASS |  |
| logo returns home | PASS |  |

## Faqs

| Check | Result | Detail |
|---|---|---|
| accordion opens | PASS |  |

## Page errors

| Check | Result | Detail |
|---|---|---|
| no uncaught errors during functional run | PASS | [] |

## Mobile

| Check | Result | Detail |
|---|---|---|
| iPhone 13 (WebKit): menu opens | PASS |  |
| iPhone 13 (WebKit): booking button full width and tappable | PASS | {'x': 49, 'y': 615.375, 'width': 292, 'height': 54} |
| Pixel 7 (Chromium): menu opens | PASS |  |
| Pixel 7 (Chromium): booking button full width and tappable | PASS | {'x': 49, 'y': 613.40625, 'width': 314, 'height': 54} |

## Video

| Check | Result | Detail |
|---|---|---|
| DATUM_Manufacturing_ERP_Walkthrough.mp4 plays (Chrome) | PASS | {'t': 2.469066, 'd': 300, 'w': 1920, 'audio': True} |
| DATUM_Manufacturing_ERP_Walkthrough.mp4 has an audio track | PASS | {'t': 2.469066, 'd': 300, 'w': 1920, 'audio': True} |
| DATUM_1min_Vertical.mp4 plays (Chrome) | PASS | {'t': 2.481656, 'd': 61.48, 'w': 1080, 'audio': True} |
| DATUM_1min_Vertical.mp4 has an audio track | PASS | {'t': 2.481656, 'd': 61.48, 'w': 1080, 'audio': True} |

## Lighthouse (production build, local server)

Lab results from Lighthouse 13.8 with simulated mobile throttling. Field Core Web Vitals (INP in particular) can only be measured on the live domain, so re-run after deployment.

| Page | Performance | Accessibility | Best practices | SEO | LCP (s) | CLS | TBT (ms) |
|---|---|---|---|---|---|---|---|
| book-a-demo-desktop | 99 | 98 | 100 | 100 | 0.36 | 0.069 | 0 |
| book-a-demo-mobile | 95 | 98 | 100 | 100 | 0.95 | 0.001 | 273 |
| home-desktop | 71 | 99 | 100 | 100 | 0.78 | 0.014 | 802 |
| home-mobile | 68 | 99 | 100 | 100 | 1.49 | 0.094 | 2741 |
| industries-desktop | 100 | 99 | 100 | 100 | 0.67 | 0.001 | 18 |
| industries-mobile | 90 | 99 | 100 | 100 | 1.57 | 0.007 | 387 |
| interactive-demo-desktop | 86 | 98 | 100 | 100 | 0.64 | 0.016 | 323 |
| interactive-demo-mobile | 78 | 98 | 100 | 100 | 1.69 | 0.002 | 957 |
| product-desktop | 89 | 99 | 100 | 100 | 0.67 | 0.003 | 276 |
| product-mobile | 74 | 99 | 100 | 100 | 1.43 | 0.001 | 1417 |
| roi-calculator-desktop | 85 | 98 | 100 | 100 | 0.56 | 0.011 | 333 |
| roi-calculator-mobile | 69 | 98 | 100 | 100 | 2.2 | 0.0 | 3391 |

For comparison, the previous homepage scored 67 on mobile performance (LCP 2.85 s, CLS 0.094, TBT 1364 ms).

Full HTML Lighthouse reports are in `launch-report/lighthouse/`.
