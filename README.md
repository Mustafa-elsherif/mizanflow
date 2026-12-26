# MizanFlow | ميزان فلو
Arabic-first, local-processing pilot for Saudi e-commerce margin and inventory decisions. Independent project; not affiliated with Salla. Working CSV prototype, not a published SaaS subscription or accounting platform.

## Run
The downloadable standalone HTML opens locally without a server. Rebuild it with `python examples/build_standalone.py mizanflow.html`.
Python 3 and a modern browser; no API keys or paid services.
```
python -m http.server 8765 --bind 127.0.0.1 --directory app
```
Open http://127.0.0.1:8765. Fictional sample loads automatically. Clear it, download the two CSV templates, map exported store data into them (no customer identifiers), and import. No external network requests, analytics, or persistent browser storage in the app; the site origin and browser must be trusted.

Run `npm test` with Node 20+; `pip install playwright && python -m playwright install chromium && python examples/browser_smoke.py` for browser tests. CI is provided, not yet run remotely.

## Data contract
- SAR ex-VAT, amounts in halalas internally. Order line amounts are totals, not per-unit; shipping/payment/advertising/return costs must already be allocated to unique lines. Include only fulfilled sales and attributable refunds; cancellations are excluded. Returns are assigned to original sale date, not cash-settlement date. No direct Salla export schema adapter yet.
- Product stock is a snapshot as of latest date in order file; current SKU unit cost is applied historically; use a period with stable costs or reconcile separately. Blank COGS is unknown; zero is explicit. Other monetary fields are required, zero must be confirmed. Missing cost suppresses aggregate contribution. Operating result requires explicitly entered fixed expenses.
- Contribution = revenue ex-VAT - refunds ex-VAT - unit cost × (shipped units - restocked units) - allocated shipping - fees - return cost - advertising. Not audited net income or a tax report. Does not calculate cash settlement or tax obligations.
- Dates with no rows count as zero observed sales; incomplete exports and stockouts bias demand estimates. Compare four simple predictors using rolling one-step MAE on recent history; not a validated independent forecast benchmark. At least 30 days; use latest snapshot only. Reorder estimate assumes seven days of review plus lead time and heuristic buffer; no incoming PO data.
- Discount simulator assumes returned goods are fully resalable; fees/shipping/ads retained. No demand elasticity.

## Commercial next steps
See docs/PILOT.md. No automatic billing, Salla OAuth, WhatsApp, production database, or merchant accounts are enabled. No claim of proven customer savings. Keep source private until business/IP decisions are made.
