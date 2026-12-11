# DATUM website: material needed from SoluLab

Internal document for marketing, sales and leadership. Not deployed.

The site makes no claim it cannot support. These sections were left out rather than filled with invented content. Each item below says what is needed, where it would go, and the format. Once supplied, each is a small change.

## 1. Social proof (highest impact on conversion)

| # | Item | Where it goes | Format and rules |
|---|---|---|---|
| 1 | **Customer logos**, 6–10 manufacturing clients who have given written permission | Home, under the hero, labelled "Manufacturers working with SoluLab" | SVG or transparent PNG, at least 300 px wide. Include written permission for each logo. |
| 2 | **Case studies**, 2–3 from manufacturing or a close industry | Home, Implementation blueprints, industry pages | For each: client name (or an approved anonymised description), challenge, what was delivered, timeline, and 2–3 measured results with the period they were measured over. Needs client sign-off. |
| 3 | **Testimonials**, 3–5 | Home, booking page, role pages | Exact quote, person's name, job title, company, photo (optional), and written permission. Quotes with a measurable outcome work best. |
| 4 | **Clutch badge**: confirm 4.9/5 and 55 reviews are current | Home trust bar (already links to the Clutch profile), footer, booking page | Optionally the official Clutch widget script. Note that it adds third-party JavaScript. |
| 5 | **Company statistics**: confirm 11+ years, 250+ people and 500+ clients | Home trust bar, booking page | Leadership confirmation. These are now labelled as SoluLab company figures, not DATUM results. |
| 6 | **Technology partner logos** (e.g. ERPNext/Frappe, cloud providers), only where a partnership or permission exists | Integrations, security | SVG plus confirmation of the partner status or the logo terms of use |
| 7 | **Certifications**, if any are held (e.g. ISO 27001, SOC 2) | Security page | Certificate copy and scope. The site claims none today. |

## 2. Video

| # | Item | Use |
|---|---|---|
| 8 | **Landscape cut of the 60–90 s overview (16:9)** | The homepage now plays the existing 1-minute **vertical** overview in a phone frame as the main video. A landscape version would suit desktop better. It can be dropped in with no layout change. |
| 9 | 3-minute executive cut (optional) | Roles page (CEO/CFO) and sales follow-up emails |
| 10 | Confirmation of the voiceover source and licence | Compliance. Captions are already added from the actual audio. |

## 3. Photography and product screens

| # | Item | Where |
|---|---|---|
| 11 | Licensed or own manufacturing photography (shop floor, CNC, packaging lines, quality lab), 6–10 images | Industries page cards and hero, roles page |
| 12 | More genuine DATUM screens for production scheduling, quality, maintenance and inventory | Product page. Today's six screens come from the walkthrough video. |

## 4. Accounts and connections (for booking and tracking)

| # | Item | Effect when supplied |
|---|---|---|
| 13 | Sales calendar link (Calendly, HubSpot Meetings or Cal.com) with availability for US, UAE and Middle East hours | Visitors pick a slot in their own timezone; the page says "booked" only after the calendar confirms. Today requests arrive by email and are tracked as `consultation_request_submitted`. |
| 14 | CRM choice, plus a form or API key (e.g. HubSpot portal and form ID) | Requests are created in the CRM directly, with UTM and context fields, and the owning sales rep is notified. Today they arrive by email with the same fields. |
| 15 | GA4 measurement ID and Microsoft Clarity project ID | All events listed in the final report start recording after cookie consent |
| 16 | Hosting decision for `www.solulab.com/datum/manufacturing` (reverse proxy to Vercel, or a static upload) | Switch `.claude/deploy.json` `live` to `production`, rebuild and deploy (steps in `deploy/README.md`) |

## 5. Approvals

| # | Item |
|---|---|
| 17 | Sign-off on every row in `claims-for-approval.md` |
| 18 | Legal review of the cookie banner wording and privacy-policy coverage of analytics |
| 19 | Indicative pricing ranges, only if SoluLab wants to publish them |
