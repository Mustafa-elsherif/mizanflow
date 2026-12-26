<div align="center">

# MizanFlow | ميزان فلو

**Know your margins. Buy smarter. Discount with confidence.**

Arabic-first commerce intelligence for Saudi merchants.

[![Live pilot](https://img.shields.io/badge/Live-Pilot-166f54)](https://mizanflow-app.onrender.com/) [![CI](https://github.com/Mustafa-elsherif/mizanflow/actions/workflows/ci.yml/badge.svg)](https://github.com/Mustafa-elsherif/mizanflow/actions/workflows/ci.yml) ![Version](https://img.shields.io/badge/version-0.1.0--pilot-blue) ![Private](https://img.shields.io/badge/source-private-lightgrey)

[Live application](https://mizanflow-app.onrender.com/) · [Verification](docs/VERIFICATION.md) · [Pilot plan](docs/PILOT.md) · [Release notes](CHANGELOG.md) · [Security](SECURITY.md)

</div>

MizanFlow turns normalized sales and cost data into practical SKU-level decisions: which products deserve a margin review, when inventory might run low, and how a proposed discount affects contribution. It is an independent, browser-local pilot, not an approved Salla app or live billing service.

## Product capabilities

| Capability | Current implementation |
| --- | --- |
| Contribution analysis | Sales, refunds, COGS, shipping, fees, returns and allocated advertising costs |
| Data quality | Reject duplicate lines and invalid amounts; withhold aggregate margin when cost is missing |
| Inventory planning | Four simple predictors selected by recent rolling MAE; lead-time and stock-based estimates |
| Pricing simulator | Contribution and break-even under explicitly entered assumptions |
| Arabic workspace | Responsive RTL interface, CSV import and report export |
| Privacy | Analysis in browser memory, no application telemetry or automatic merchant-data upload |

## Measured pilot evidence

| Measure | Result |
| --- | ---: |
| Automated regression tests | 19/19 |
| Desktop/mobile Chromium smoke | Passed |
| Fictional input | 360 lines, 6 SKUs, 60 days |
| Net sales (ex-VAT) | SAR 101,828 |
| Contribution after entered variable costs | SAR 24,244.23 |
| Negative-contribution SKUs | 2 |

The dataset is synthetic, not merchant revenue or demonstrated savings. The contribution figure is not audited net income.

[CI evidence](https://github.com/Mustafa-elsherif/mizanflow/actions/runs/52020164880) · [Example results](docs/DEMO_RESULT.json)

## Architecture

```mermaid
flowchart LR
    A[Normalized order and product CSV] --> B[Local validation]
    B --> C[Integer-halala margin engine]
    B --> D[Rolling inventory forecasts]
    C --> E[Arabic decision dashboard]
    D --> E
    F[Pricing assumptions] --> G[Discount simulation]
    G --> E
    E --> H[Local report export]
```

## Quick start

Open the [live pilot](https://mizanflow-app.onrender.com/). Start with fictional data, then download the two templates and import normalized, non-personal financial data. No account or API key is needed for this pilot.

## Run
The downloadable standalone HTML opens locally without a server. Rebuild it with `python examples/build_standalone.py mizanflow.html`.
Python 3 and a modern browser; no API keys or paid services.
```
python -m http.server 8765 --bind 127.0.0.1 --directory app
```
Open http://127.0.0.1:8765. Fictional sample loads automatically. Clear it, download the two CSV templates, map exported store data into them (no customer identifiers), and import. No external network requests, analytics, or persistent browser storage in the app; the site origin and browser must be trusted.

Run `npm test` with Node 20+; `pip install playwright && python -m playwright install chromium && python examples/browser_smoke.py` for browser tests. CI has passed the Node and Chromium checks.

## Data contract
- SAR ex-VAT, amounts in halalas internally. Order line amounts are totals, not per-unit; shipping/payment/advertising/return costs must already be allocated to unique lines. Include only fulfilled sales and attributable refunds; cancellations are excluded. Returns are assigned to original sale date, not cash-settlement date. No direct Salla export schema adapter yet.
- Product stock is a snapshot as of latest date in order file; current SKU unit cost is applied historically; use a period with stable costs or reconcile separately. Blank COGS is unknown; zero is explicit. Other monetary fields are required, zero must be confirmed. Missing cost suppresses aggregate contribution. Operating result requires explicitly entered fixed expenses.
- Contribution = revenue ex-VAT - refunds ex-VAT - unit cost × (shipped units - restocked units) - allocated shipping - fees - return cost - advertising. Not audited net income or a tax report. Does not calculate cash settlement or tax obligations.
- Dates with no rows count as zero observed sales; incomplete exports and stockouts bias demand estimates. Compare four simple predictors using rolling one-step MAE on recent history; not a validated independent forecast benchmark. At least 30 days; use latest snapshot only. Reorder estimate assumes seven days of review plus lead time and heuristic buffer; no incoming PO data.
- Discount simulator assumes returned goods are fully resalable; fees/shipping/ads retained. No demand elasticity.


## Deployment and roadmap

The private main branch deploys the `app/` directory as a Render static site. Builds run `npm test`. GitHub Actions verifies calculations and browser behavior.

Merchant accounts, PostgreSQL tenant storage, approved Salla/Zid OAuth, opt-in WhatsApp alerts and payments are future production gates. Proposed pricing is not live billing. No guarantee of savings or profit.

## Ownership and contact

Maintained by Mustafa Elsherif. Private commercial source; no open-source license granted. For pilot and partnership inquiries use the owner's existing business correspondence. See [security](SECURITY.md) and [pilot scope](docs/PILOT.md).
