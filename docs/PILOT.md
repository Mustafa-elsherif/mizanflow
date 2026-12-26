# Saudi pilot plan — 26 December 2026

## Positioning
Sell decisions, not another generic dashboard: which SKUs lose contribution, which deserve a purchase-order review, and what discount is safe under explicit assumptions. Initial target: Saudi apparel/accessories/beauty stores with recurrent returns and reliable SKU cost data. This is a hypothesis, not a validated market gap.

## Verified market references
- Ribh: 49 SAR/month listed, Salla app https://apps.salla.sa/en/app/969974638
- Safi: 79 SAR/month listed https://apps.salla.sa/en/app/1692714443
- Tibyan: 149 SAR/month listed https://apps.salla.sa/en/app/75637960
Prices observed at research time, check plan/conditions/tax before quoting. Competition is real; none of the prices proves willingness to pay for this product.

## Offer to opted-in merchants
One free private diagnostic from normalized anonymized CSV; no card, no passwords. Proposed founding price 99 SAR/month after explicit agreement, with recurring analysis and monthly review if actually delivered. Proposed growth 199 SAR/month only when weekly follow-up is operational. No guaranteed savings, no automatic charge. Pilot success: five consenting merchants, three complete datasets, at least two paid commitments, measure time-to-analysis and decisions accepted; stop or revise if no willingness to pay. All targets, not actual traction.

## Integration and production gates
1. Register verified Salla Partners developer account and app; request minimum product/order scopes, test store and documented return semantics. https://docs.salla.dev/create-app and https://docs.salla.dev/doc-421118 . Never ask for merchant password.
2. Build server-side OAuth state, encrypted tokens, refresh/revocation, signed webhooks, tenant-isolated PostgreSQL, auth and deletion/export. Reconcile actual exports and fees, VAT, order states and allocation with merchant accountant. No secrets in GitHub.
3. Validate rolling forecasts on real consented history, stockout and seasonal effects, compare baseline; define business metrics and independent evaluation. Then add opt-in daily alerts, not unapproved WhatsApp blasting.
4. Confirm eligibility and terms for Saudi partner payouts, tax, data protection, legal business registration and subscription billing. Choose a compliant payment processor only after account approval. No collection of payments yet.
5. Deploy private source to a trusted static host for initial pilot; production OAuth backend must be HTTPS and independently reviewed.

## Outreach channels (official organizational contacts, not scraped personal addresses)
- Salla Partners: partners@salla.sa — publicly invites partner inquiries; https://partners.salla.com/contact-us ; they request full name, email, phone, partnership type and details. Ask about Egyptian developer onboarding, sandbox, scope and fees. Do not claim official partner status.
- Creative Things: partnerships@creativethings.sa — organizational partnership channel published at https://creativethings.sa/ ; supports Salla/Zid and analytics. Ask for an opt-in pilot introduction, not their clients' details.
- Commergio: https://www.commergio.com/partners — partnership application page; review terms before submission.
- Salla strategic partnership: https://salla.com/partnerships — formal inquiry route.

Saudi PDPL direct-marketing requirements include consent when processing personal data for direct marketing, clear sender and opt-out. Official regulation: https://istitlaa.scbc.gov.sa/en/Transportation/NDMO/IMPLEMENTINGPDPL/Pages/default.aspx . Do not scrape personal emails or mass-send; seek consent via approved partnership channels, use opt-in merchant invitations, honor declines. Obtain local legal review before commercial outreach.
