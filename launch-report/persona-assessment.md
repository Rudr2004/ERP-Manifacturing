# DATUM website: persona usability assessment (heuristic)

Internal document for marketing and product. Not deployed.

**Method.** This is a **heuristic expert review**, not research with real users. For each of seven buyer personas I walked the most likely path on the release build at desktop and phone sizes. That path starts from a campaign link or search, goes through the pages that persona would read, and ends at the booking form. I rated four things from 1 (poor) to 5 (strong):
- **Relevance:** does the persona quickly see their own problem?
- **Clarity:** can they understand what DATUM does for them?
- **Trust:** is there enough evidence to act on?
- **Path to booking:** how easy is the next step?

Scores are judgement, not measurement. Validate them with 5–8 moderated sessions or Clarity recordings after launch.

## Summary

| Persona | Entry point tested | Relevance | Clarity | Trust | Path to booking | Main gap |
|---|---|---|---|---|---|---|
| CEO / Managing director | `/` then `/roles#ceo` | 5 | 5 | 3 | 5 | No customer proof (logos, case studies) |
| CFO / Finance | `/roles#cfo` then ROI calculator | 5 | 4 | 3 | 5 | Wants indicative investment ranges; ROI report is now in Advanced |
| COO / Operations | `/challenges#production-delays` | 5 | 5 | 3 | 5 | Wants a named reference in their segment |
| Plant head | `/industries#metal-fabrication` then interactive demo | 5 | 4 | 3 | 4 | Shop-floor screens are limited to six real views |
| Supply chain head | `/roles#supply-chain` then use cases | 4 | 4 | 3 | 5 | Supplier-risk claims need product sign-off |
| Quality head | `/roles#quality` then challenges | 4 | 4 | 3 | 5 | Traceability and certification questions; no certifications claimed |
| CIO / IT head | `/integrations` then security | 4 | 4 | 3 | 4 | Wants an architecture document and named, proven connectors |

Trust scores 3 for every persona for the same reason: the site has no client logos, case studies or testimonials. These were deliberately not invented. Supplying them (see `marketing-assets-needed.md`) is the biggest remaining lift for every persona.

## Persona walk-throughs

### 1. CEO / Managing director: "Where are we losing money, and is this worth a meeting?"
- **Works:**
  - the hero states the outcome;
  - the 1-minute video sits beside a three-problem summary;
  - the closing section repeats the money question with four concrete agenda points and "30 minutes. No obligation.";
  - one red CTA per section.
- **Friction:**
  - company stats were readable as DATUM results; they are now labelled as SoluLab's company track record;
  - no peer proof.
- **Recommendation:** add 2–3 manufacturing case studies with measured results to the homepage, under the video.

### 2. CFO / Finance: "What is the payback, and can I show my board?"
- **Works:**
  - the ROI calculator gives annual savings, one-time cash release (kept separate) and payback;
  - the methodology note explains the scrap/margin double-count fix;
  - USD/AED conversion;
  - "Download ROI report (PDF)" is back, in the Advanced section rather than under the estimate card (as requested earlier);
  - the cost/pricing page separates one-time from recurring costs.
- **Friction:** no indicative investment ranges, so the CFO must book to learn cost.
- **Recommendation:** publish ranges if approved, or add "typical project sizes" without prices.

### 3. COO / Operations: "Will this fix late deliveries?"
- **Works:**
  - `/challenges#production-delays` opens straight on the late-deliveries diagnostic;
  - the challenge carries into the booking form, so the specialist sees it;
  - the interactive demo shows orders at risk and the cause.
- **Friction:** wants a reference from a similar plant.
- **Recommendation:** add a delivery-performance case study when available.

### 4. Plant head: "Will my supervisors actually use this?"
- **Works:**
  - the industry page is configured per segment;
  - the interactive demo opens without a form;
  - the modules respond to clicks;
  - the tour is now clearly labelled as a guided tour with sample data, so expectations are honest.
- **Friction:** the interactive workspace is dense on a phone (usable, with horizontal module tabs); shop-floor screens are few.
- **Recommendation:** add genuine production-scheduling and shop-floor screens; consider a phone-first "tour highlights" view.

### 5. Supply chain head: "Can it warn me before a shortage hits an order?"
- **Works:**
  - the supply-chain role page and the supplier-risk use case;
  - the walkthrough's resin-shortage example shows cross-plant cover.
- **Friction:** predictive supplier-delay claims are pending product sign-off (see claims list).
- **Recommendation:** after sign-off, add one quantified example (days of warning, orders protected).

### 6. Quality head: "Traceability, scrap and audits."
- **Works:**
  - the scrap and rework challenge;
  - the quality module in the interactive demo;
  - softened security and certification wording, so nothing over-claims.
- **Friction:** no certifications are listed, which quality buyers often look for first.
- **Recommendation:** list any certifications SoluLab actually holds, with scope.

### 7. CIO / IT head: "Will it integrate, and is it secure?"
- **Works:**
  - the integrations map;
  - the "confirmed during scoping" honesty on connectors;
  - the security page with access control, AI governance and data residency options;
  - ERPNext core named openly.
- **Friction:** wants an architecture diagram download and proof that named connectors already exist.
- **Recommendation:** add a one-page architecture PDF; mark connectors as "delivered before" or "built to order" after engineering confirms.

## Cross-persona findings (heuristic)

1. **Path to booking is strong everywhere.**
   - There is one dominant CTA per section.
   - The form has three required fields.
   - Context from campaign links, roles, industries, challenges and readiness results is carried in, and the visitor chooses whether to share their readiness score.
   - The visitor's timezone is detected and shown.
2. **Honesty is consistent.** Sample data, estimates and the self-assessment are labelled as what they are. This protects trust, but it makes the lack of real proof more visible.
3. **Biggest lift:** real social proof (logos, case studies, testimonials), then genuine module screens and a landscape overview video.
4. **Validate after launch** using Clarity recordings (form fields are masked), funnel events from campaign landing to consultation request or meeting booked, and 5–8 moderated sessions with real manufacturing buyers.
