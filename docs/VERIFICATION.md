# Verification — 26 December 2026
- Node 22: 19/19 unit tests passed (money arithmetic, invalid input, CSV parsing, duplicates, COGS/restocked versus damaged returns, missing-cost abstention, stock forecast and scenario arithmetic, spreadsheet formula escaping, safe numeric range).
- Chromium: generated standalone HTML tested in-memory with Playwright at 1440×900 and 390×844; demo loaded, six rows rendered, no document overflow, discount changed output, clear/reset worked; CSV template downloads, file upload, report download worked; no page errors or network requests observed. This tests the single-file build, not deployed site or real mobile hardware.
- HTTP-based browser smoke could not run locally: Chromium policy ERR_BLOCKED_BY_ADMINISTRATOR for localhost. Included CI workflow is configured, not run remotely.
- Fictional dataset: 360 lines, 6 SKUs, 60 days, 101,828 SAR net revenue, 24,244.23 SAR contribution (not net income), two negative-contribution SKUs. No actual merchant data, no external validation or savings claims.
- No GitHub repo or public deployment created. No subscription billing, OAuth, WhatsApp, production database, user accounts or email delivery verified.
