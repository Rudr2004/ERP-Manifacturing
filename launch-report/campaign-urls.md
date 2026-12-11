# DATUM campaign URL master list

Internal document for marketing and sales. Every URL below was opened in Chrome and checked automatically: the page must open with the
right industry, role, challenge, use case or module already selected, and that choice must carry into the Book a Demo form.

**Result: 137/137 URLs passed** (tested on http://127.0.0.1:5500; JavaScript errors during the run: 0).

Public addresses today start with `https://erpmanifacturing.vercel.app`. After the move to `https://www.solulab.com/datum/manufacturing`, the same paths work under that address.

## How to build a campaign link

1. Pick the page and the friendly name from the tables below, e.g. `/industries#metal-fabrication`.
2. Add campaign tags **before** the `#`: `/industries?utm_source=linkedin&utm_medium=paid&utm_campaign=metal-q1#metal-fabrication`.
3. If an ad platform strips the `#` part, use the query form instead: `/industries?segment=metal-fabrication`, `/roles?role=coo`, `/challenges?challenge=production-delays`.
4. Tags and choices are remembered for the visit and arrive with the booking request (UTM source, medium, campaign, content, landing page).

Recommended UTM values: `utm_source` = linkedin, google, email, whatsapp, event; `utm_medium` = paid, cpc, organic, newsletter, sales; `utm_campaign` = short-segment-or-persona-and-quarter.


## Industry

| URL | Opens | Tested |
|---|---|---|
| `/industries#auto` | Automotive components | Pass |
| `/industries#auto-components` | Automotive components | Pass |
| `/industries#automotive` | Automotive components | Pass |
| `/industries#automotive-components` | Automotive components | Pass |
| `/industries#beverage` | Food & beverage | Pass |
| `/industries#chem` | Chemicals & pharma | Pass |
| `/industries#chemicals` | Chemicals & pharma | Pass |
| `/industries#chemicals-and-pharma` | Chemicals & pharma | Pass |
| `/industries#chemicals-pharma` | Chemicals & pharma | Pass |
| `/industries#electrical` | Electrical & electronics | Pass |
| `/industries#electrical-and-electronics` | Electrical & electronics | Pass |
| `/industries#electrical-electronics` | Electrical & electronics | Pass |
| `/industries#electronics` | Electrical & electronics | Pass |
| `/industries#fabrication` | Metal fabrication | Pass |
| `/industries#food` | Food & beverage | Pass |
| `/industries#food-and-beverage` | Food & beverage | Pass |
| `/industries#food-beverage` | Food & beverage | Pass |
| `/industries#industrial-machinery` | Industrial machinery | Pass |
| `/industries#machinery` | Industrial machinery | Pass |
| `/industries#metal` | Metal fabrication | Pass |
| `/industries#metal-fabrication` | Metal fabrication | Pass |
| `/industries#packaging` | Plastics & packaging | Pass |
| `/industries#pharma` | Chemicals & pharma | Pass |
| `/industries#pharmaceuticals` | Chemicals & pharma | Pass |
| `/industries#plastics` | Plastics & packaging | Pass |
| `/industries#plastics-and-packaging` | Plastics & packaging | Pass |
| `/industries#plastics-packaging` | Plastics & packaging | Pass |

## Role

| URL | Opens | Tested |
|---|---|---|
| `/roles#ceo` | CEO / MD | Pass |
| `/roles#cfo` | CFO / Finance | Pass |
| `/roles#cio` | CIO / IT | Pass |
| `/roles#coo` | COO / Operations | Pass |
| `/roles#cto` | CIO / IT | Pass |
| `/roles#finance` | CFO / Finance | Pass |
| `/roles#founder` | CEO / MD | Pass |
| `/roles#general-manager` | CEO / MD | Pass |
| `/roles#head-of-operations` | COO / Operations | Pass |
| `/roles#it` | CIO / IT | Pass |
| `/roles#it-head` | CIO / IT | Pass |
| `/roles#managing-director` | CEO / MD | Pass |
| `/roles#md` | CEO / MD | Pass |
| `/roles#operations` | COO / Operations | Pass |
| `/roles#owner` | CEO / MD | Pass |
| `/roles#plant` | Plant head | Pass |
| `/roles#plant-head` | Plant head | Pass |
| `/roles#plant-manager` | Plant head | Pass |
| `/roles#procurement` | Supply chain | Pass |
| `/roles#production-manager` | Plant head | Pass |
| `/roles#purchasing` | Supply chain | Pass |
| `/roles#quality` | Quality | Pass |
| `/roles#quality-head` | Quality | Pass |
| `/roles#quality-manager` | Quality | Pass |
| `/roles#supply` | Supply chain | Pass |
| `/roles#supply-chain` | Supply chain | Pass |

## Challenge

| URL | Opens | Tested |
|---|---|---|
| `/challenges#cash-flow` | Cash tied up in stock | Pass |
| `/challenges#cost-overruns` | Margin erosion | Pass |
| `/challenges#delays` | Late deliveries | Pass |
| `/challenges#delivery` | Late deliveries | Pass |
| `/challenges#delivery-delays` | Late deliveries | Pass |
| `/challenges#downtime` | Machine downtime | Pass |
| `/challenges#excess-inventory` | Cash tied up in stock | Pass |
| `/challenges#inventory` | Cash tied up in stock | Pass |
| `/challenges#late-deliveries` | Late deliveries | Pass |
| `/challenges#late-orders` | Late deliveries | Pass |
| `/challenges#maintenance` | Machine downtime | Pass |
| `/challenges#margin` | Margin erosion | Pass |
| `/challenges#margin-erosion` | Margin erosion | Pass |
| `/challenges#material-shortages` | Material shortages | Pass |
| `/challenges#on-time-delivery` | Late deliveries | Pass |
| `/challenges#production-delays` | Late deliveries | Pass |
| `/challenges#quality` | Quality | Pass |
| `/challenges#real-time-visibility` | No real-time visibility | Pass |
| `/challenges#rework` | Quality | Pass |
| `/challenges#scrap` | Quality | Pass |
| `/challenges#scrap-rework` | Quality | Pass |
| `/challenges#shortages` | Material shortages | Pass |
| `/challenges#stock` | Cash tied up in stock | Pass |
| `/challenges#unplanned-downtime` | Machine downtime | Pass |
| `/challenges#visibility` | No real-time visibility | Pass |
| `/challenges#working-capital` | Cash tied up in stock | Pass |

## Use case

| URL | Opens | Tested |
|---|---|---|
| `/use-cases#ai` | exec-ai | Pass |
| `/use-cases#ai-insights` | exec-ai | Pass |
| `/use-cases#capacity` | capacity-schedule | Pass |
| `/use-cases#cash` | cash-receivables | Pass |
| `/use-cases#costing` | job-costing | Pass |
| `/use-cases#delays` | promise-dates | Pass |
| `/use-cases#delivery` | promise-dates | Pass |
| `/use-cases#downtime` | predictive-maint | Pass |
| `/use-cases#forecast` | demand-forecast | Pass |
| `/use-cases#inspection` | inspections | Pass |
| `/use-cases#inventory` | inventory-optimise | Pass |
| `/use-cases#job-costing` | job-costing | Pass |
| `/use-cases#maintenance` | predictive-maint | Pass |
| `/use-cases#margin` | job-costing | Pass |
| `/use-cases#on-time-delivery` | promise-dates | Pass |
| `/use-cases#planning` | mrp | Pass |
| `/use-cases#production` | shop-floor | Pass |
| `/use-cases#quality` | scrap-rework | Pass |
| `/use-cases#quotes` | costed-quotes | Pass |
| `/use-cases#quoting` | costed-quotes | Pass |
| `/use-cases#receivables` | cash-receivables | Pass |
| `/use-cases#scheduling` | capacity-schedule | Pass |
| `/use-cases#scrap` | scrap-rework | Pass |
| `/use-cases#shop-floor` | shop-floor | Pass |
| `/use-cases#shortages` | supplier-risk | Pass |
| `/use-cases#stock` | inventory-optimise | Pass |
| `/use-cases#suppliers` | supplier-risk | Pass |
| `/use-cases#warehouse` | barcode-warehouse | Pass |

## Interactive demo

| URL | Opens | Tested |
|---|---|---|
| `/interactive-demo#automotive` | Automotive components | Pass |
| `/interactive-demo#automotive-components` | Automotive components | Pass |
| `/interactive-demo#beverage` | Food & beverage | Pass |
| `/interactive-demo#cash` | Cash module | Pass |
| `/interactive-demo#chemicals` | Chemicals & pharma | Pass |
| `/interactive-demo#chemicals-pharma` | Chemicals & pharma | Pass |
| `/interactive-demo#command` | Command center module | Pass |
| `/interactive-demo#downtime` | Maintenance module | Pass |
| `/interactive-demo#electrical` | Electrical & electronics | Pass |
| `/interactive-demo#fabrication` | Metal fabrication | Pass |
| `/interactive-demo#finance` | Cash module | Pass |
| `/interactive-demo#food-and-beverage` | Food & beverage | Pass |
| `/interactive-demo#food-beverage` | Food & beverage | Pass |
| `/interactive-demo#industrial-machinery` | Industrial machinery | Pass |
| `/interactive-demo#inventory` | Cash tied up in stock | Pass |
| `/interactive-demo#maintenance` | Maintenance module | Pass |
| `/interactive-demo#margin` | Margin erosion | Pass |
| `/interactive-demo#metal-fabrication` | Metal fabrication | Pass |
| `/interactive-demo#overview` | Command center module | Pass |
| `/interactive-demo#packaging` | Plastics & packaging | Pass |
| `/interactive-demo#pharma` | Chemicals & pharma | Pass |
| `/interactive-demo#plastics-packaging` | Plastics & packaging | Pass |
| `/interactive-demo#production` | Production module | Pass |
| `/interactive-demo#quality` | Quality | Pass |
| `/interactive-demo#shop-floor` | Production module | Pass |
| `/interactive-demo#stock` | Cash tied up in stock | Pass |

## Query + UTM

| URL | Opens | Tested |
|---|---|---|
| `/industries?segment=metal-fabrication&utm_source=linkedin&utm_medium=paid&utm_campaign=metal-q1` | Metal fabrication | Pass |
| `/roles?role=coo&utm_source=google&utm_medium=cpc&utm_campaign=coo-erp` | COO / Operations | Pass |
| `/challenges?challenge=production-delays&utm_source=email&utm_medium=newsletter&utm_campaign=delays` | Late deliveries | Pass |
| `/industries?utm_source=linkedin&utm_medium=paid&utm_campaign=auto-uae#automotive` | Automotive components | Pass |
