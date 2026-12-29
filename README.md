# Financial Agent Atlas

**83 tools for AI and markets, each with one question worth asking before you trust the output.**

[Open the live Atlas](https://joshglobal.github.io/financial-agent-atlas/) · [Browse on GitHub](DIRECTORY.md) · [Download ZIP](https://github.com/Joshglobal/financial-agent-atlas/archive/refs/heads/main.zip) · [Explore the data](atlas.json)

A filing assistant can cite the wrong quarter. A spreadsheet can balance with the wrong assumptions. A backtest can count fills that never happened. This guide pairs each project with a concrete way to investigate where its answer could go wrong.

**[Field note 01 · A right answer from the wrong price](research/01-what-did-the-agent-know.md)**

One rule got five of seven comparisons right. It used the right update only four times. [Try the exercise](https://github.com/Joshglobal/market-quote-check) with your own assistant.

![Atlas preview showing three featured tools, search, filters and research questions](preview.png)

## Start with a task

| I want to… | Start here | First check |
| --- | --- | --- |
| Learn how an agent reaches a trading decision | [awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading) · [via @51bodila](https://x.com/51bodila/status/2131510522814091535) | Reproduce a course example with the same inputs before reading the agent's explanation. |
| Evaluate AI on a finance assignment | [DeepFinance](https://www.juliusresearch.ai/blog/deep-finance) · [via @0interestrates](https://x.com/0interestrates/status/2118473925902635507) | Read the [methods](https://arxiv.org/abs/2611.10926). How does the rubric score the process behind a spreadsheet result? |
| Investigate a simulated fill | [Monte](https://github.com/monad-xyz/monte) and [HftBacktest](https://github.com/nkaz001/hftbacktest) | How does each framework estimate the volume ahead of an order when the feed groups orders by price? |
| Check an AI-generated company report | [TradingAgents](https://github.com/TauricResearch/TradingAgents) and [SEC EDGAR](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | Match a figure to the filing, units and reporting period. |

[Research agents](DIRECTORY.md#research-agents) · [Market data](DIRECTORY.md#market-data) · [Portfolios](DIRECTORY.md#portfolios) · [Backtesting](DIRECTORY.md#backtesting) · [Execution](DIRECTORY.md#execution) · [Agent infrastructure](DIRECTORY.md#agent-infrastructure)

## A price touch can hide a missed fill

Suppose a simulated buy order joins a first-in, first-out queue at $100. The order is for 10 units. A seller then trades 25 units at that price against the buy queue. Assume no cancellations, hidden orders or other events.

| Volume ahead | Sell volume left after orders ahead | Filled |
| ---: | ---: | ---: |
| 10 | 15 | 10 of 10 |
| 20 | 5 | 5 of 10 |
| 30 | 0 | 0 of 10 |

All three histories show a trade at $100. A chart alone cannot tell you which fill to record. When reading a replay tool's docs, look for how it estimates queue position and when it considers your order active. These are invented numbers for a hand calculation. No simulator was run.

## How to read the atlas

Each entry identifies its source type and the date of the underlying research note. This December 2026 edition includes earlier notes rewritten for clarity. The review covers public materials. Depth varies, and a date does not certify current availability. The two X posts credit discovery. The extra references on the three latest additions link to a research paper or a specific README revision.

This educational directory offers no investment advice. Listing a tool does not imply endorsement. No third-party trading software or performance claims were tested. Check current pricing, access, licensing and permissions with the provider. Some linked projects support live orders or signing. The atlas itself has no account connections.

## Use it offline

Extract the ZIP and open `index.html` in your browser. No installation or server is required. Search for a topic like `funding`, filter by area or bookmark tools. Bookmarks use browser storage when available and can be lost when you move the file. Only following an external link requires a connection.

## Corrections and reuse

[Report a factual error or broken link](CONTRIBUTING.md). This is a public edition. No open-source license has been selected. The linked projects have their own terms.

## Rebuild locally

The catalog lives in [atlas.json](atlas.json). The [build script](build.py) uses Python 3.9+ and the standard library.

```sh
python3 build.py
python3 build.py --check
python3 -B -m unittest
```

The check validates the catalog and verifies that the generated directory and offline file match their sources. It does not contact providers or test trading software.
