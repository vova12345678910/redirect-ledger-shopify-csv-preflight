# Redirect Ledger Shopify CSV Preflight

<!-- studio-checkout -->
[![Buy Studio Edition ($49) — Instant Download](https://img.shields.io/badge/Buy%20Studio%20Edition%20%C2%B7%20%2449-Instant%20Download-086149?style=for-the-badge)](https://app.lava.top/products/3782ce7b-e88d-4e7e-b760-9c5189ac2c99)

**Redirect Ledger Agency** · Before migration, trace redirect loops and missing routes without checking URLs one by one. [Try the free browser checker](https://developer-release-checks.peakedart9.chatgpt.site/#redirect)
<!-- /studio-checkout -->

[![License: MIT](https://img.shields.io/badge/license-MIT-12654c.svg)](https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight/blob/main/LICENSE)
Free checker and CLI under MIT. Paid downloads are licensed separately.

Catch a self-loop before importing redirects. The free Action checks one Shopify CSV offline for conflicting sources and malformed paths.


**Paid edition** — Trace multi-hop cycles and chains, check historical coverage and export CSV, JSON and HTML.

```text
Before  [exit 1]  2 distinct sources; 1 findings.
After   [exit 0]  2 distinct sources; 0 findings.
```

Change the destination of /old from /old to /new.

**Median 29.91 ms · p95 32.13 ms** · First output line shown for each run. 40 local processes on macOS ARM64, Python 3.11.0, corrected fixture, one warm-up. Includes process startup. Nearest-rank p95 is the 38th sorted duration. These timings describe this small check only.

[![Verify release fixtures](https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight/actions/workflows/verify.yml?query=branch%3Amain)

## Reproduce the result

Run in a fresh clone using Bash. The example creates or replaces the named fixture files. The first check intentionally exits 1.

```bash
printf '%s' 'Redirect from,Redirect to
/old,/old
/help,/support
' > redirects.csv
python3 check.py redirects.csv
printf '%s' 'Redirect from,Redirect to
/old,/new
/help,/support
' > redirects.csv
python3 check.py redirects.csv
```

## Run the free check in CI

Save as `.github/workflows/release-check.yml`. Commit your input files or adjust the paths to your own checked-out data.

```yaml
name: Release check
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: vova12345678910/redirect-ledger-shopify-csv-preflight@7dbe4aeaac8e4b98e8744809374d1af88f8f7787
        with:
          candidate: 'redirects.csv'
```

## What the paid report adds

The paid example finds a cycle between /cycle and /legacy and an uncovered /lost path. A single-file self-loop test cannot detect that coverage gap.

**Illustrative cost calculation** — If 300 manual URL checks take 12 seconds each, that is one hour. At $60 per hour, reducing that to a 10-minute exception review saves $50.

## File format and limitations

Catch duplicate and conflicting source rows, obvious reserved paths, malformed destinations and self-loops before importing a UTF-8 Shopify redirect CSV. Supply the headers `Redirect from,Redirect to`. A source should be a bare path such as /old-page. External destinations require http or https. Uses Python 3.9+ locally and never contacts a store.

Run `python3 check.py redirects.csv`. The exit status is 0 for a clean input, 1 for findings and 2 for input errors. 

[View the HTML report produced by the paid example](https://developer-release-checks.peakedart9.chatgpt.site/samples/redirect-example.html).

**Included sample guarantee.** With Python 3.9 or later, the four Agency example inventories report a cycle through `/cycle` and `/legacy` and an uncovered `/lost` path. The CLI exits 1 and writes HTML, CSV and JSON findings.

[Redirect Ledger Agency — $49 perpetual agency license](https://app.lava.top/products/3782ce7b-e88d-4e7e-b760-9c5189ac2c99) compares a proposal against an existing export, checks historical coverage, traces chains and cycles, and produces report files for client handoff.

[Shopify redirect requirements](https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect)
