# DATUM website: claims that need SoluLab approval before launch

Internal document. Not deployed.

Each claim below appears on the public site. Wording has already been softened where it read as a firm commitment, and no certifications are claimed anywhere. Product, security and leadership owners should mark each row **Approve**, **Change** or **Remove**. Anything not approved should be removed before go-live.

## 1. Company statistics (homepage, footer, booking page, brochure)

| Claim | Where | Needs |
|---|---|---|
| Rated 4.9/5 on Clutch from 55 client reviews | Home trust bar (links to clutch.co/profile/solulab), footer, booking page, brochure | Confirm current rating and review count on the live Clutch profile |
| 11+ years building enterprise software and AI | Home trust bar | Leadership confirmation |
| 250+ engineers, architects and consultants | Home trust bar | HR / leadership confirmation |
| 500+ clients across industries | Home trust bar, booking page | Leadership confirmation |

## 2. Product capabilities

| Claim | Where | Needs |
|---|---|---|
| AI forecasts demand by SKU and customer, with seasonality | Product, use cases, industries, roles, FAQs | Product team: available today, or roadmap? |
| Predicts late supplier deliveries and the orders affected | Product, use cases, challenges, blueprints | Product team |
| Predicted ship dates and readiness checks on every order | Home, product, screenshots | Product team |
| Margin forecast on open orders, with an explanation of drivers | Home, product, industries, screenshots | Product team |
| Predictive maintenance / machines likely to fail (site states it needs machine or sensor history) | Product, use cases, roles, interactive demo | Product team: confirm the history and data prerequisites |
| AI assistant answers within the user's permissions and lists sources | Home, product, security, roles | Product team: confirm permission-aware retrieval exists today |
| AI drafts actions (maintenance requests, invoices, transfers) that people approve | Walkthrough video, product, security | Product team |
| Live OEE, schedule adherence, bottleneck warnings | Brochure, product, industries | Product team: live OEE needs machine connectivity |
| "Real-time" job costing and live KPIs | Brochure, use cases, challenges | Product team: define the refresh interval |
| Machines connect through OPC-UA, Modbus, vendor drivers or MQTT via an edge gateway | FAQs, integrations, roles | Engineering: which gateways and drivers have been delivered |
| Named connectors: SAP, Oracle, Dynamics, Tally, QuickBooks, Xero, Sage, Shopify, WooCommerce, Microsoft Entra ID, Google SSO | Integrations, FAQs, roles | Engineering: which are proven and which would be custom builds (site says "confirmed during scoping") |
| AI layer included rather than sold as an add-on; no per-seat licences on the ERP core | FAQs, pricing | Commercial approval |

## 3. Delivery and commercial

| Claim | Where | Needs |
|---|---|---|
| First phase live in 10–16 weeks after a 2–3 week discovery sprint | Home, product, FAQs, pricing, blueprints, brochure | Delivery head |
| Fixed-fee discovery sprint; fixed price per phase; milestone billing | Pricing | Commercial approval |
| Process owner time of 20–30% during a phase | FAQs, readiness assessment | Delivery head |
| Blueprint "typical target ranges", e.g. gross margin +2–4 pts within 2 quarters (labelled as targets, not results) | Implementation blueprints | Delivery head: are the ranges defensible? |
| KPI improvement "typically within one to two quarters of go-live" | Challenges | Delivery head |
| ROI calculator improvement factors (conservative / expected / ambitious) | ROI calculator, interactive demo | Finance or product: validate the factor table |
| "A specialist replies within one business day" | Booking page, email modal | Sales operations SLA |

## 4. Security and compliance

| Claim | Where | Needs |
|---|---|---|
| TLS on all connections; encryption at rest depends on hosting | Security, brochure, integrations | Security team |
| SSO through OAuth 2.0 / OpenID Connect (Entra ID, Google Workspace), LDAP / Active Directory; SAML through IdP or connector | Security, FAQs, roles | Security team |
| Two-factor authentication, password policies, session timeouts, IP restrictions | Security | Security team |
| Automated backups at least daily; restore testing, RPO/RTO and disaster recovery set out in service terms | Security, brochure | Security / infrastructure team |
| Each customer runs a dedicated instance; data stays in the chosen region | Security | Infrastructure team |
| Code review for SoluLab extensions; regular framework and dependency updates | Security | Engineering |
| Customers may run penetration tests by arrangement | Security Q&A | Security team |
| Controls that support GDPR and India's DPDP Act (not a compliance claim) | Security Q&A | Legal |
| Keeps the records ISO 9001, IATF 16949, FSSC 22000 and GMP ask for (certification stays with the customer) | Roles | Quality / legal |
| AI model hosting: providers under enterprise data terms, or models in the customer's cloud | Security | Security / AI team |

## 5. Videos

| Item | Needs |
|---|---|
| Captions were generated from the voiceover and proof-read. Two words clipped at segment boundaries were restored: "Ask DATUM what depends on line C2" (1-minute video) and "Standard cost was $18.40" (walkthrough). | Marketing: confirm against the script |
| The walkthrough uses a fictional company (Apex Precision Components, Maya Rao). It is presented as a product walkthrough, not a customer story. | Marketing: keep, or add an on-screen "illustrative scenario" card |

## Changes already made in this pass

- Security: "Automated daily backups and restore testing" now reads "Automated daily backups, with restore testing set out in your service terms".
- Security: "Documented disaster recovery procedure" now reads "Disaster recovery approach agreed in your service terms".
- Brochure: "Backups with tested restores" now reads "Automated backups, restore testing agreed upfront".
- Brochure: "Encryption in transit and at rest" now reads "Encryption in transit; at rest depending on hosting".
- Roles: "provides the records… that ISO 9001… require" now reads "keeps the records… that standards such as ISO 9001… ask for".
- Roles: "encryption" now reads "encrypted connections".
- Product: a new "Standard / Configured for your plant / Needs your data or connections" panel separates standard functionality from tailored work.
- ROI calculator: scrap savings are no longer double-counted inside margin recovery.

## Added in the production-release pass (December 2026)

| Claim or wording | Where | Needs |
|---|---|---|
| "SoluLab company track record · across all software and AI projects, not DATUM-specific results" above the four company statistics | Home trust bar | Marketing: confirm the label. It separates SoluLab's company history from DATUM product results. |
| "Identify cost-saving opportunities, production bottlenecks and relevant ERP solutions in a personalised 30-minute session with our manufacturing specialists." | Home closing section and all 14 page CTA bands | Sales: confirm every session can cover all four agenda points |
| "Sessions run Monday to Friday; tell us in the notes if Sunday suits you better." (shown to visitors in the UAE and Middle East) | Booking form, preferred-time field | Sales: confirm Middle East working-week cover |
| "Sessions are available across US Eastern to Pacific business hours." (shown to visitors in the USA) | Booking form, preferred-time field | Sales: confirm US time-zone cover |
| "A DATUM manufacturing specialist will email you within one business day to confirm a time." | Booking confirmation (when no calendar is connected) | Sales: confirm the response SLA |
| "Guided product tour · sample company and prepared data, not a live system" and "Prepared sample answers for this guided tour" | Interactive demo | Product: confirm wording |
| Spelling: the site uses British spelling ("personalised", "optimise"). The brief's copy used "personalized". | Site-wide | Marketing: confirm British spelling for a US/UAE audience, or ask for a US-spelling pass |
