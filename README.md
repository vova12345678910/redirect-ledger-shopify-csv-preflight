# Redirect Ledger

**Trace a Shopify redirect loop before migration.** Scan one redirect CSV for cycles, self-loops, duplicate sources, conflicting destinations and malformed paths.

[Try the free browser checker](https://developer-release-checks.peakedart9.chatgpt.site/#redirect) · [Run the CLI](#run-locally) · [Use the GitHub Action](#github-action)

[![License: MIT](https://img.shields.io/badge/license-MIT-12654c.svg)](https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight/blob/main/LICENSE)
[![Verify release fixtures](https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight/actions/workflows/verify.yml?query=branch%3Amain)

## Run locally

The CLI and Action are free under MIT. Use Python 3.9+ with no additional packages. The example deliberately exits 1. Your files stay on the machine running the check.

```bash
git clone --depth 1 https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight.git
cd redirect-ledger-shopify-csv-preflight
python3 check.py examples/redirects.csv
```

```text
3 distinct sources; 1 findings.
cycle 1
Finding {'line': 3, 'source': '/new', 'target': '/sale', 'rule': 'cycle', 'action': 'Break the loop across CSV lines 3, 4'}
```

Lines 3 and 4 send shoppers between /new and /sale. Point /sale at /final to break the loop.

## Input and limits

Use `Redirect from` and `Redirect to` columns. Sources must be bare root-relative paths. Cycle detection follows local paths and strips destination queries and fragments. External destinations end a walk. This check makes no HTTP requests and cannot tell which store routes are live.

## GitHub Action

Replace the failing example paths with your own checked-in files. This example follows main. Pin a reviewed commit SHA for reproducible runs.

```yaml
name: Redirect Ledger
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: vova12345678910/redirect-ledger-shopify-csv-preflight@main
        with:
          candidate: examples/redirects.csv
```

Exit 0 means the check passed. Exit 1 flags a finding. Exit 2 indicates an input or configuration error. Run the regression tests with `python3 -m unittest discover -s tests -v`.

## Optional Studio edition

Check historical coverage against multiple inventories, trace chains and export CSV, HTML and JSON findings. [View a sample report](https://developer-release-checks.peakedart9.chatgpt.site/samples/redirect-example.html).

<!-- studio-checkout -->
[**Redirect Ledger Studio · $19 one-time download · USDT BEP20**](https://developer-qa-checkout-counts.peakedart9.chatgpt.site/buy/redirect-ledger)
<!-- /studio-checkout -->
