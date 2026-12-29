# Financial Agent Atlas

83 tools · Updated 2026-12-28

[Research agents](#research-agents) · [Market data](#market-data) · [Portfolios](#portfolios) · [Backtesting](#backtesting) · [Execution](#execution) · [Agent infrastructure](#agent-infrastructure)

Entries identify the kind of public source consulted. Dates refer to the underlying research notes. Tool behavior and investment results are unverified.

## Research agents

### [ai-berkshire](https://github.com/xbtlin/ai-berkshire)

Use Claude Code or Codex to draft a company analysis and challenge its central assumptions.

**Research question** · Does the opposing case cite independent evidence that could overturn the original thesis?

Project repository · 2026-11-14

### [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund)

Watch investor-persona agents analyze stocks while a portfolio manager agent combines their views into a decision.

The README calls it an educational proof of concept that places no real trades. It keeps paper trading ledgers.

**Research question** · Does the final decision change when you remove one persona agent?

Project repository · 2026-12-26

### [AlphaSift](https://github.com/ZhuLinsen/alphasift)

Screen stocks across seven markets with rules, then let a model re-rank the results and flag red flags in filings.

**Research question** · Does the published paper benchmark enter at the next open, after the screen was produced?

Project repository · 2026-12-28

### [awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading)

Learn quantitative trading with 51bodila’s course, then inspect how a team of agents debates a trade idea.

The README lists 13 backtests. This atlas has not run them. The separate trading desk can incur model fees. It places paper orders on Alpaca by default, and live trading stays off until you switch it on.

**Research question** · Can you reproduce one backtest with fixed inputs before the agents interpret its results?

Project repository · 2026-12-26 · [Additional reference](https://github.com/51bodila/awesome-chatgpt-trading/blob/8c9a1d24c4cd9ac144cdf980c842ee4e40c85daa/README.md#L40) · [Original post by @51bodila](https://x.com/51bodila/status/2131510522814091535)

### [Claude for Financial Services](https://github.com/anthropics/financial-services)

Adapt Anthropic’s reference workflows for banking research, company analysis and reconciling financial records.

**Research question** · Which source documents and connector permissions does the chosen workflow require to reproduce an example?

Project repository · 2026-11-06

### [Claude Trading Skills](https://github.com/tradermonty/claude-trading-skills)

Use Claude skills for market regime checks, stock screening, backtest audits and a trade journal.

The README says the skills support research and never authorize live trading.

**Research question** · Does each backtest state its costs and data period before showing results?

Project repository · 2026-12-26

### [daily\_stock\_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)

Collect market news and stock analysis into scheduled reports, dashboards and notifications.

**Research question** · Does each report distinguish publication time from the local exchange’s closing time?

Project repository · 2026-11-06

### [DeepFinance](https://www.juliusresearch.ai/blog/deep-finance)

See how Julius Research evaluates AI on 21 private equity and investment banking tasks involving documents and spreadsheets.

Julius grades both the work process and the deliverable. Compare the task mix, model setup and grading criteria. A rubric score cannot establish trading performance.

**Research question** · How does the benchmark score a correct spreadsheet value when the model cannot justify the assumption behind it?

Benchmark study · 2026-12-13 · [Additional reference](https://arxiv.org/abs/2611.10926) · [Original post by @0interestrates](https://x.com/0interestrates/status/2118473925902635507)

### [Dexter](https://github.com/virattt/dexter)

Give a financial research question to an autonomous agent that plans tasks, pulls market data and checks its own work.

**Research question** · Can you trace each figure in the answer to the data request that produced it?

Project repository · 2026-12-26

### [Donut D0](https://getdonut.ai/)

Explore how Donut D0 combines conversational research, backtests and execution across crypto, perpetual futures and prediction markets.

The product page says trades need confirmation by default.

**Research question** · Can you enable market monitoring without giving the agent authority to place an order?

Product page · 2026-12-26

### [Drex for Finance](https://www.nace.ai/drex/finance)

Explore specialized models for reviewing financial filings, evaluating credit applications and flagging possible fraud.

**Research question** · Which evaluation datasets reflect the applicant population or document types you intend to study?

Product page · 2026-11-06

### [Everything Claude Trading](https://github.com/brainbytes-dev/everything-claude-trading)

Browse Claude Code skills for portfolio analysis, derivatives research and quantitative risk calculations.

The repository holds a single commit, the v1.0.0 release from March 15, 2026.

**Research question** · Which examples include an independent calculation you can reproduce with the same inputs?

Project repository · 2026-12-26

### [Finance Agent Benchmark](https://www.vals.ai/benchmarks/fabv2-1)

See how Vals AI scores AI agents on financial analyst tasks such as comparables, precedents and modeling from public filings.

Version 2.1 was updated on December 22, 2026. Its test set is private and graded by a jury of three models.

**Research question** · Which checks count as dealbreakers, and how often does an answer pass every check rather than earn partial credit?

Benchmark study · 2026-12-28

### [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT)

Study how financial language models are trained and evaluated on tasks such as sentiment classification.

**Research question** · Were duplicate news stories removed across training and test sets before sentiment evaluation?

Project repository · 2026-11-14

### [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot)

Generate equity research reports with agents that leave calculations to deterministic code.

**Research question** · Which numbers in the report come from code, and which come from the model?

Project repository · 2026-12-26

### [Gemini Enterprise for Financial Services](https://cloud.google.com/ai/financial-services)

Explore how financial institutions connect Gemini to research materials, skills and a financial research agent for credit and portfolio analysis.

Google lists the offering as a preview.

**Research question** · Do retrieved documents respect each analyst’s existing access permissions throughout the workflow?

Product page · 2026-12-26

### [Kronos](https://github.com/shiyu-coder/Kronos)

Explore a forecasting model that takes sequences of market price bars as input.

The model and fine-tuning scripts are published openly. The last commit before this review was on April 13, 2026.

**Research question** · How do forecasts compare with repeating the last observed price over the same horizon?

Project repository · 2026-12-26

### [LangAlpha](https://github.com/ginlix-ai/langalpha)

Run research and trading agents that work in your own brokerage account within permissions you set.

The hosted version is in beta. Trades reach a real brokerage account when you connect one.

**Research question** · Which actions can the agent take without a fresh approval from you?

Project repository · 2026-12-26

### [Minara](https://minara.ai/)

Describe a trading idea in plain language, backtest it against a buy-and-hold baseline, and compare automated strategies across crypto, stocks and prediction markets.

The product pages show order confirmations and an Autopilot mode. Check whether a strategy is simulated or live.

**Research question** · Do both simulations start on the same date and use the same fees and reinvestment assumptions?

Product page · 2026-12-26

### [Senpi](https://senpi.ai/)

Explore an AI trading assistant for Hyperliquid that tests strategy variations on a simulated exchange before live trading.

Strategies run first in HyperSim, a simulated exchange using live Hyperliquid prices, and can then trade with your own funds.

**Research question** · Which actions can the assistant take without requesting a second confirmation?

Product page · 2026-12-26 · [Additional reference](https://senpi.ai/pricing)

### [TradingAgents](https://github.com/TauricResearch/TradingAgents)

Ask a company research question in the terminal and follow the numbered sources for the figures in the answer.

**Research question** · Do the cited filing, reporting period and units support the exact figure in the answer?

Project repository · 2026-12-13

### [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading)

Follow an agent’s research idea into a historical backtest, then a paper portfolio, and inspect the resulting experiment.

December 2026 releases add paper portfolios and live trading through supported brokers within limits you set. Check which mode is active.

**Research question** · Can you rerun an experiment with the original data, settings and generated code?

Project repository · 2026-12-26

## Market data

### [Alpha Vantage](https://www.alphavantage.co/)

Combine equity data with exchange rates, commodities and economic indicators in one research workflow.

**Research question** · Which timestamps, time zones and adjustment rules apply to each series?

Product page · 2026-11-06

### [CoinGecko API](https://github.com/coingecko/coingecko-typescript)

Request cryptocurrency prices and market data from CoinGecko through its TypeScript library or MCP server.

**Research question** · Is a quoted price aggregated across exchanges, and from which time window?

Project repository · 2026-12-28

### [Cryptofeed](https://github.com/bmoscon/cryptofeed)

Cryptofeed streams trades and order book updates from multiple cryptocurrency exchanges over WebSocket connections.

**Research question** · How does each connector rebuild the order book after a gap in updates?

Project repository · 2026-11-06

### [CryptoRank](https://cryptorank.io/)

Follow a token’s fundraising history, vesting schedule and upcoming supply unlocks.

**Research question** · Does the dataset distinguish scheduled unlocks from tokens that have already moved onchain?

Product page · 2026-11-06

### [FactSet Portfolio Analytics MCP](https://developer.factset.com/mcp/factset-portfolio-analytics-mcp)

Retrieve portfolio performance, attribution and risk reports from FactSet through an agent.

FactSet announced a limited release in June 2026.

**Research question** · Which benchmark, date range and portfolio version underpin the attribution figures?

Provider documentation · 2026-12-26

### [Financial Datasets](https://www.financialdatasets.ai/)

Match reported company financials and earnings figures to the filings that support them.

**Research question** · Can each figure be traced to a filing date, reporting period and source document?

Product page · 2026-11-06

### [Fiscal.ai](https://fiscal.ai/)

Review a public company’s reported financial statements alongside analyst estimates in a research terminal, data feed or MCP connector.

**Research question** · Can you retrieve the figures and estimates that were available on a particular past date?

Product page · 2026-12-26

### [FRED and ALFRED](https://fred.stlouisfed.org/docs/api/fred/)

Reconstruct what an economic indicator showed on a past date, before later revisions.

**Research question** · Which release was available on the observation date, and when did the next revision arrive?

Provider documentation · 2026-11-06

### [Korea Stock MCP](https://github.com/jjlabsio/korea-stock-mcp)

Search Korean company disclosures on DART and fetch KRX trading data through an MCP server.

**Research question** · Does a figure come from the original filing or a later correction, and which reporting period does it cover?

Project repository · 2026-12-28

### [Loris data API](https://loris.tools/api)

Compare funding snapshots with settlement events, open interest and order book depth.

**Research question** · How does the eight-hour funding figure compare with the exchange’s actual settlement interval?

Product page · 2026-12-01

### [LSEG MCP](https://www.lseg.com/en/solutions/ai-finance-solutions/lseg-mcp)

Retrieve licensed company estimates, Reuters reporting and fixed income data through an agent.

**Research question** · Which datasets can the account access, and how recently was each estimate updated?

Product page · 2026-11-06

### [Massive MCP](https://github.com/massive-com/mcp_massive)

Give an assistant access to Massive’s US market data API, formerly Polygon.io, including real-time and tick data.

The README calls the server experimental and subject to breaking changes.

**Research question** · Does each returned price state whether it is real-time, delayed or end of day?

Project repository · 2026-12-28

### [OpenBB](https://openbb.co/)

OpenBB brings financial data from multiple providers into research scripts, dashboards and AI assistants.

In 2026 OpenBB formed the non-profit OpenBQ to steward its technology and announced that it is open-sourcing its full product suite.

**Research question** · Can a researcher identify the original provider and observation timestamp for each data point?

Product page · 2026-12-26

### [prediction-market-analysis](https://github.com/Jon-Becker/prediction-market-analysis)

Analyze a large public dataset of Polymarket and Kalshi markets and trades with ready-made scripts.

**Research question** · When was each market’s data collected, and are closed or delisted markets included?

Project repository · 2026-12-26

### [Radon](https://radon.run/)

Compare options volatility with reported activity from trades that took place away from public exchanges, then see how the terminal turns a view into a defined-risk trade.

Order execution runs through Interactive Brokers.

**Research question** · How does the terminal distinguish the time of a trade from its reporting time?

Product page · 2026-12-26

### [S&amp;P Global AI Data Portal](https://www.spglobal.com/market-intelligence/en/solutions/artificial-intelligence/ai-ready-data)

Query company fundamentals, analyst consensus and credit information through a shared data portal.

**Research question** · Can the response identify the underlying dataset and date for each returned value?

Product page · 2026-11-06

### [SEC EDGAR](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)

Retrieve a company’s SEC filings and compare structured accounting facts across reports.

**Research question** · Do the chosen accounting tags use matching units, reporting periods and filing versions?

Provider documentation · 2026-11-06

### [Surf (AskSurf)](https://docs.asksurf.ai/overview)

Query crypto wallet, token, exchange and prediction market data through chat, an API or an MCP server.

**Research question** · Which source and observation time accompany each returned balance or market quote?

Provider documentation · 2026-12-26

### [Tardis.dev](https://tardis.dev/)

Tardis.dev supplies historical exchange data for reconstructing order books and replaying trades and funding updates.

**Research question** · Does the archive include a starting snapshot and uninterrupted updates for the selected market and date?

Product page · 2026-11-06

## Portfolios

### [Deploy Finance](https://deploy.finance/)

Inspect how Deploy Finance delegates trading on Hyperliquid to an agent funded in USDC.

Two agents were live in December 2026: a market-neutral funding rate agent and a directional one with a higher minimum.

**Research question** · What happens to existing positions and open orders when the user revokes an agent’s permissions?

Product page · 2026-12-26

### [Ghostfolio](https://github.com/ghostfolio/ghostfolio)

Track holdings, performance and dividends across accounts in open-source wealth management software you can host yourself.

**Research question** · How does the performance figure treat deposits and withdrawals made during the period?

Project repository · 2026-12-28

### [Liminal](https://liminal.money/)

Compare customized hedged positions on Hyperliquid with the platform’s separately issued tokenized products.

**Research question** · What collateral backs each product, and who can redeem it under which conditions?

Product page · 2026-11-06

### [MaverickMCP](https://github.com/wshobson/maverick-mcp)

Keep a local portfolio, watchlist and trade journal that an assistant can analyze, screen and backtest through MCP.

Core tools use Yahoo Finance data through yfinance, an unofficial source.

**Research question** · How does the server handle missing or adjusted prices from its free data source?

Project repository · 2026-12-28

### [Octav](https://octav.fi/)

Review portfolio exposure and trace changes in value back to tagged transactions.

**Research question** · How does the report classify a transfer between two addresses in the same portfolio?

Product page · 2026-11-06

### [Plaid Investments](https://plaid.com/docs/investments/)

Read holdings and transaction histories from investment accounts with the account holder’s permission.

**Research question** · How recently did each institution refresh its holdings, and are pending transactions included?

Provider documentation · 2026-12-13

### [QuantStats](https://github.com/ranaroussi/quantstats)

QuantStats turns a series of returns into reports covering drawdowns and other measures of risk.

**Research question** · How does the report count recovery time when a drawdown extends beyond the sample?

Project repository · 2026-11-06

### [Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib)

Build portfolios with mean-risk, risk-parity and hierarchical optimization models in Python.

**Research question** · How much do the weights change when you re-estimate inputs on a slightly different date range?

Project repository · 2026-12-28

### [Silvia](https://www.cfosilvia.com/)

Bring assets and debts together to review how individual balances contribute to total net worth.

**Research question** · How does the dashboard handle duplicate accounts, stale balances and transfers between linked accounts?

Product page · 2026-11-06

### [skfolio](https://github.com/skfolio/skfolio)

Skfolio lets researchers compare portfolio allocation methods under specified constraints using cross-validation.

**Research question** · Does each validation split estimate portfolio weights using only observations available before the test period?

Project repository · 2026-11-06

### [Wealthfolio](https://github.com/afadil/wealthfolio)

Track investments, net worth and spending in a local-first desktop and mobile app.

Optional brokerage syncing is read-only.

**Research question** · Which figures depend on a manual entry, and which come from a synced brokerage?

Project repository · 2026-12-28

## Backtesting

### [AI-Trader](https://github.com/HKUDS/AI-Trader)

Compare model trading decisions on historical data with the AI-Trader bot, or study how agents share signals and copy trades on AI-Exchange.

Since December 25, 2026 the repository holds two separate projects. The README says the hosted platform is under maintenance.

**Research question** · Did the compared agents use the same dates, data access, starting balances and transaction costs?

Project repository · 2026-12-26

### [FinRL](https://github.com/AI4Finance-Foundation/FinRL)

Train and evaluate reinforcement learning trading agents on historical market data.

The README points live and production use to its successor, FinRL-X.

**Research question** · Does the test period sit entirely after the training period?

Project repository · 2026-12-26

### [Freqtrade / FreqAI](https://github.com/freqtrade/freqtrade)

Freqtrade supports historical simulations and paper trading, while FreqAI adds model training and retraining.

**Research question** · Does each retraining window exclude all data from the period being predicted?

Project repository · 2026-12-13

### [gs-quant](https://github.com/goldmansachs/gs-quant)

The gs-quant toolkit supports financial instrument valuation, risk calculations and historical strategy tests in Python.

Its APIs require client credentials that Goldman Sachs issues to institutional clients.

**Research question** · Which calculations run locally, and which require access to an external market data service?

Project repository · 2026-12-26

### [HftBacktest](https://github.com/nkaz001/hftbacktest)

HftBacktest replays order book data to simulate how queue position and latency affect order fills.

The repository had no commits between December 23, 2025 and this review.

**Research question** · How does the queue model treat cancellations when individual order identifiers are missing?

Project repository · 2026-12-26

### [LEAN (QuantConnect)](https://github.com/QuantConnect/Lean)

QuantConnect’s LEAN engine simulates how strategies respond to market events across different asset classes.

**Research question** · How does the engine align timestamps when exchanges follow different trading calendars?

Project repository · 2026-12-13

### [machine-trading](https://github.com/lgalabru/machine-trading)

Compare AI-generated strategies in hidden scenarios using an offline simulation of Solana markets.

The README calls live execution an experimental by-product that can submit real transactions on Solana.

**Research question** · Can a second run reproduce the same order events from identical inputs?

Project repository · 2026-12-26

### [Monte](https://github.com/monad-xyz/monte)

Study order book replay and market making in Monte, a Rust and Python project from monad-xyz.

The README describes order-by-order queues for detailed feeds and queue estimates for aggregated feeds. It also describes configurable latency and live execution. The atlas has not tested fill accuracy.

**Research question** · If a trade reaches your quoted price, how much volume still has to clear ahead of your order?

Project repository · 2026-12-13 · [Additional reference](https://github.com/monad-xyz/monte/blob/8e643771eef9eb7cbf61bd6509ae6e3004942f39/README.md#L22)

### [NautilusTrader](https://github.com/nautechsystems/nautilus_trader)

NautilusTrader combines Python and Rust for simulating market events and connecting strategies to multiple venues.

**Research question** · Do historical replays and exchange connections deliver order updates in the same sequence?

Project repository · 2026-12-13

### [Planar.jl](https://github.com/BubbleParticles/Planar.jl)

Study how a Julia trading framework tests strategy rules against historical data.

**Research question** · Which order types and fill assumptions does the backtest support for the selected market?

Project repository · 2026-12-13

### [Qlib](https://github.com/microsoft/qlib)

Compare quantitative models using a shared dataset, training pipeline and historical evaluation period.

**Research question** · Are feature transformations fitted only on training data before the evaluation period begins?

Project repository · 2026-12-13

### [RD-Agent](https://github.com/microsoft/RD-Agent)

Follow Microsoft’s agent as it proposes, codes and tests factors and models on Qlib.

**Research question** · Are generated factors scored on a period the agent never saw while proposing them?

Project repository · 2026-12-26

### [VectorBT](https://github.com/polakowo/vectorbt)

VectorBT simulates many parameter combinations on the same historical data for side-by-side portfolio analysis.

**Research question** · Can a signal calculated at the close trigger a simulated fill at that same close?

Project repository · 2026-11-06

## Execution

### [CCXT](https://github.com/ccxt/ccxt)

CCXT provides a common interface for requesting market data, checking balances and submitting exchange orders.

**Research question** · Which exchanges express order quantities in contracts instead of units of the underlying asset?

Project repository · 2026-11-06

### [Hummingbot](https://github.com/hummingbot/hummingbot)

Build market making and execution bots that run across centralized and decentralized exchanges.

Bots trade with real funds on connected exchanges. Condor, a separate project, adds Telegram and web controls.

**Research question** · What does a strategy do when one venue’s order book feed lags or drops?

Project repository · 2026-12-26

### [Hyperliquid Python SDK](https://github.com/hyperliquid-dex/hyperliquid-python-sdk)

Request market data and place orders on Hyperliquid from Python with the exchange’s official SDK.

The examples sign orders with a private key, so they can trade real funds.

**Research question** · Does the agent wallet have only the permissions it needs, separate from the main account key?

Project repository · 2026-12-28

### [ib\_async](https://github.com/ib-api-reloaded/ib_async)

Connect Python code to Interactive Brokers through TWS or IB Gateway with an asynchronous community library.

From December 15, 2026, Interactive Brokers requires TWS or IB Gateway 10.50.1 or later, which only ib\_async 3.x supports.

**Research question** · Does the code confirm whether it is connected to a paper or a live account before sending an order?

Project repository · 2026-12-28

### [Interactive Brokers APIs](https://www.interactivebrokers.com/campus/ibkr-api-page/web-api-trading/)

Compare Interactive Brokers interfaces for retrieving balances, requesting quotes and managing orders.

**Research question** · Does a paper account receive live or delayed quotes for the instrument you are studying?

Provider documentation · 2026-12-13

### [pmxt](https://github.com/pmxt-dev/pmxt)

Request prediction market data and submit orders to Polymarket, Kalshi and other venues through one interface.

**Research question** · How does it match one event across venues that word or settle it differently?

Project repository · 2026-12-26

### [pybit](https://github.com/bybit-exchange/pybit)

Bybit’s pybit connector gives Python applications access to exchange requests, streaming updates and spread orders.

**Research question** · Which spread order events arrive over WebSocket, and which require a separate status request?

Project repository · 2026-11-06

### [Tread](https://www.tread.fi/)

Study how a large order gets split across exchanges or spread over time.

**Research question** · If one exchange stops responding, how does the system account for outstanding orders there?

Product page · 2026-11-06

### [True Markets trading API](https://truemarkets.co/)

Compare the ways a trading application or an assistant can submit orders for crypto, tokenized stocks and perpetual futures on True Markets.

**Research question** · Can you trace a submitted order through cancellation, rejection and partial fills?

Product page · 2026-12-26

### [Vizier trading skill](https://github.com/pedrobraiti/vizier-trading-skill)

Trace how Vizier converts Scout research into calculated order quantities for Valet to handle.

Paper and shadow modes come first, and live orders wait for your approval by default. No commits since July 13, 2026.

**Research question** · Can you inspect rounding, allocation limits and the proposed quantity before any order is submitted?

Project repository · 2026-12-26

## Agent infrastructure

### [Alpaca MCP](https://alpaca.markets/mcp-server)

Connect an assistant to Alpaca market data, account information and order functions through MCP.

**Research question** · How do you verify that the connected environment is a paper account before testing?

Product page · 2026-11-06

### [Bybit MCP Server](https://github.com/bybit-exchange/trading-mcp)

Connect an assistant to Bybit’s official MCP server for market data, trading, positions and account tools.

**Research question** · Can you give the assistant read-only keys and keep order and withdrawal tools switched off?

Project repository · 2026-12-28

### [Coinbase AgentKit](https://github.com/coinbase/agentkit)

Give a software agent a wallet interface and a set of actions across supported blockchains.

**Research question** · Which actions can the wallet provider refuse even if an agent requests them?

Project repository · 2026-12-13

### [NOFX](https://github.com/NoFxAiOS/nofx)

Inspect how a trading platform routes model decisions to exchange adapters and risk checks.

**Research question** · What prevents an order outside the configured limits from reaching the exchange?

Project repository · 2026-11-14

### [OpenAlice](https://github.com/TraderAlice/OpenAlice)

Review how an assistant proposes, records and submits trading decisions through a broker connection.

**Research question** · Which actions require explicit confirmation, and which can proceed autonomously?

Project repository · 2026-11-14

### [TradeMemory protocol](https://github.com/mnemox-ai/tradememory-protocol)

Give a trading agent a local memory of past fills that surfaces losing patterns before it acts.

**Research question** · Can you see which past trades the agent was shown before each decision?

Project repository · 2026-12-26

### [Valet](https://github.com/pedrobraiti/agentic-trading-mcp)

Connect an assistant to quote, position and order tools for Interactive Brokers equities and spot crypto through two MCP servers.

Dry-run and paper modes are on by default. Live orders need an explicit setting. No commits since July 13, 2026.

**Research question** · Can the connection be restricted to reading quotes and positions without granting order permissions?

Project repository · 2026-12-26

### [Xero MCP](https://github.com/XeroAPI/xero-mcp-server)

Connect an assistant to accounting records such as invoices and contacts in Xero.

**Research question** · Which organization is selected, and can the connection be restricted to reading records?

Project repository · 2026-11-06
