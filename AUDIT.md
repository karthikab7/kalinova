# Website audit and release checks — 9 December 2026

## Findings resolved

- Earlier demo and homepage agreed, but the pass-rate denominator was implicit:
  all records were counted, including a missing outcome. Current report explicitly
  uses completed outcomes and preserves unresolved records alongside the rate.
- The original 12-row synthetic CSV is unchanged. Independent checks find nine
  PASS rows, two FAIL rows and one missing outcome. Completed rate is 9/11 =
  81.8%; lines A/B/C are 100.0% / 66.7% / 66.7%.
- Two occurrences of one repeated ID are retained and flagged. There are 11
  unique IDs, seven audit entries across six records, not seven rejected records.
- Interactive JSON, static HTML, downloaded results and Python text output use
  the same report. Source links show exactly which original rows need review.
- Existing public spelling **Gautham K** is preserved. BMCRI is described only as
  his education. No clients, endorsements, funding or new certification is claimed.
- No monitored business mailbox was verified. The existing founder LinkedIn
  profile remains the enquiry route; the site explains the sign-in/message step.
  There is no form with a missing delivery backend.

## Design and product changes

Report automation and dashboards lead. Each service defines a buyer problem,
a small first deliverable and concrete outputs. Websites have a separate offer.
The astronomy page links the existing MIT-licensed Workbench v0.3.0, distinguishes
browser FITS inspection from local CSV tools, and makes no extraction/fitting claims.
Real dashboard and synthetic astronomy screenshots replace generic mockups.
Existing company mark, indigo palette and public company identity are retained.
The first paid scope is one input, one output and agreed acceptance checks.

## Repeatable checks

- Four Python unit tests: known fixture totals, duplicate preservation, invalid
  dates/results and absent denominator, malformed schema rejection, published
  report/text consistency. No production data are used.
- Browser: all line filters, downloaded JSON counts/rates, source-row navigation,
  no-JavaScript static fallback, image loading, absence of JS errors, no form,
  existing LinkedIn enquiry href, mobile menu and Escape focus behaviour.
- Layout at 320, 390, 768 and 1440 CSS pixels: no horizontal document overflow;
  tables have their own scrolling containers. Desktop/mobile screenshots inspected.
- Native links/buttons/selects, labelled controls, skip link, visible keyboard
  focus and reduced-motion rules. Primary text/button colour pairs checked for
  WCAG AA text contrast; this is not a full assistive-technology certification.
- Relative source/assets and internal fragment targets checked for both pages.
  Social metadata uses canonical public URLs and a 1200×630 preview image.

## Limits

External LinkedIn delivery and logged-in messaging cannot be verified without
sending a message; no message was sent. The website does not take submissions.
The demo cannot import user spreadsheets or refresh a live data source. Those
are proposed pilot deliverables. No telescope-specific products, extraction,
model fitting or physical inference are added by the company website release.
