# Kalinova Private Limited — company website

Public site: https://karthikab7.github.io/kalinova/

Static HTML, CSS and native JavaScript; no build step or runtime dependencies.
GitHub Pages publishes `main` at the repository root. All product assets and links work under `/kalinova/`.

## Local preview and checks

From this repository:

```sh
python3 -m http.server 8006 --bind 127.0.0.1
# Open http://127.0.0.1:8006/
python3 demo/make_report.py demo/weekly_test_log.csv --write
python3 demo/build_snapshot.py
python3 -m unittest discover -s tests -v
```

Optional browser checks need Python Playwright and Chromium:

```sh
SITE_BASE=http://127.0.0.1:8006/ python3 tests/browser_check.py
```

The Python report writes `demo/report.json` and `demo/summary_output.txt`.
The snapshot builder updates the marked dashboard sections in `index.html`.
The browser filters the same report JSON; its JSON download preserves the filter,
source SHA-256, calculation policy, records and row-level audit entries.
The original CSV is unchanged. The earlier script/output are retained in
`demo/archive_2026-12-09/` with their historical denominator explained.

## Two-minute walkthrough

1. Open **Working demo**: all data are explicitly synthetic.
2. Inspect 12 records, 11 completed outcomes and the 81.8% pass rate.
3. Filter line B: 4 records, 3 completed, 2 passes, 66.7%.
4. Follow an audit entry to its original source row. Download the selected JSON.
5. Open **Websites** or **R&D**, then **Discuss a paid pilot**.

## What the demo means

PASS / (PASS + FAIL), after trimming and uppercasing result labels.
9 PASS, 2 FAIL, 1 missing result; 11 completed records from 12 raw rows.
There are 11 unique IDs. Both duplicate occurrences remain: no guessed deduplication.
Seven audit entries affect six records; multiple entries may refer to the same row.
Rates are record-based, not unique-device yield. Missing results remain visible and
are excluded from the completed-result denominator. Actual calendar dates are checked.

This is a CSV demonstration, not a deployed client integration. Native Excel,
Google Sheets, scheduled refresh, authentication and delivery require a scoped pilot.
The dashboard uses only bundled public synthetic data and submits no data.

## Enquiries and first paid engagement

Enquiries open the founder's existing LinkedIn profile. Sign-in may be required
and messaging availability depends on LinkedIn. No delivery backend or pretend
form is present. An owned, monitored business mailbox has not been confirmed.

A first pilot covers one approved source, agreed validation rules, one report or
view, reconciliation against the source, source code and handover notes. Scope,
fee and acceptance checks are agreed before work; no price or turnaround is implied.

## Astronomy integration

`astronomy.html` documents the public **Kalinova Astronomy Workbench** v0.3.0.
The browser FITS viewer is linked to its existing GitHub Pages deployment, with
an actual synthetic screenshot and precise input/output limits. CSV light-curve
and optical-spectrum explorers are labelled as local Python tools and link to
canonical documentation. No unpublished research or telescope data are bundled.

## Release verification

See `AUDIT.md` for findings, calculation checks, layout checks and known limits.
No emails or LinkedIn messages are sent by this project.
