# Redirect Ledger Shopify CSV Preflight

Catch duplicate and conflicting source rows, obvious reserved paths, malformed destinations and self-loops before importing a UTF-8 Shopify redirect CSV. Supply the headers `Redirect from,Redirect to`. A source should be a bare path such as /old-page. External destinations require http or https. Uses Python 3.9+ locally and never contacts a store.

[Try the interactive redirect example](https://developer-release-checks.peakedart9.chatgpt.site/#redirect).

Run `python3 check.py redirects.csv`. The exit status is 0 for a clean input, 1 for findings and 2 for input errors. In a workflow, check out your files, call this Action and set its `candidate` input to the CSV path.

**Included sample guarantee.** With Python 3.9 or later, the four Agency example inventories report a cycle through `/cycle` and `/legacy` and an uncovered `/lost` path. The CLI exits 1 and writes HTML, CSV and JSON findings.

[Redirect Ledger Agency — $49 perpetual agency license](https://app.lava.top/products/3782ce7b-e88d-4e7e-b760-9c5189ac2c99) compares a proposal against an existing export, checks historical coverage, traces chains and cycles, and produces report files for client handoff.

[Shopify redirect requirements](https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect)
