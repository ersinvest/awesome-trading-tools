# Contributing

Suggestions and corrections are welcome. Use the [issue forms](../../issues/new/choose).

## How to add or fix an entry

`README.md` is generated, so do not edit it. Every entry is one line in [`data/tools.json`](data/tools.json):

```json
{"section": "stock-screeners", "name": "Example", "url": "https://example.com", "description": "Stock screener with technical filters"}
```

Section ids are in [`data/sections.json`](data/sections.json). Change the data file, run `python3 scripts/build.py` and send both files in a pull request. If you would rather not touch the files, open an issue and we do it.

## What gets listed

- A tool for trading or investing in public markets: charting, screening, research, data, backtesting, automation, options, portfolio tracking, journaling, tax.
- Commercial products, free services and open-source libraries all qualify.
- It is live, and anyone can sign up for it, download it or install it.
- An open-source project is maintained, not archived, and has at least 50 GitHub stars.

## What does not

- Signal services, paid trading groups, courses and managed accounts.
- Brokers and exchanges. A broker's trading platform or API can be listed.
- Papers, books, courses, strategy write-ups and example repositories.
- Prediction markets, payments, wallets and blockchain developer tooling.
- Tools that are closed, invite-only or not yet released.
- Anything that promises returns.

## How an entry is written

Each tool gets one line: its name and a description of 4 to 12 words that says what it does, with no final period and no marketing words. For a library, name the language.

## Listing is free

Nobody can pay to be added, moved up or described more favourably. If you work for the tool you suggest, say so in the issue. It does not count against you.

## Corrections

If a link or description is wrong, open a correction issue with a link to the page that shows the right information.
