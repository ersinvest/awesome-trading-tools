# Awesome Trading Tools [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of 1,194 tools for traders, investors and quants: platforms, data services and open-source libraries, grouped by what they do.

## Contents

- [Charting & Technical Analysis](#charting--technical-analysis)
  - [Charting platforms](#charting-platforms)
  - [Order flow & volume profile](#order-flow--volume-profile)
  - [TradingView & Pine Script](#tradingview--pine-script)
  - [Charting libraries](#charting-libraries)
  - [Technical indicator libraries](#technical-indicator-libraries)
- [Screeners & Scanners](#screeners--scanners)
  - [Stock screeners](#stock-screeners)
  - [Real-time momentum scanners](#real-time-momentum-scanners)
  - [Options flow & unusual activity](#options-flow--unusual-activity)
  - [ETF & fund screeners](#etf--fund-screeners)
  - [Crypto screeners](#crypto-screeners)
- [Research & Fundamentals](#research--fundamentals)
  - [Stock research platforms](#stock-research-platforms)
  - [Financials & valuation](#financials--valuation)
  - [Filings, insiders & ownership](#filings-insiders--ownership)
  - [Earnings & transcripts](#earnings--transcripts)
  - [Macro & economic data](#macro--economic-data)
- [News & Market Intelligence](#news--market-intelligence)
  - [News feeds & terminals](#news-feeds--terminals)
  - [Sentiment & social data](#sentiment--social-data)
  - [Alternative data](#alternative-data)
- [Market Data](#market-data)
  - [Market data APIs & vendors](#market-data-apis--vendors)
  - [Fundamentals data APIs](#fundamentals-data-apis)
  - [Options data](#options-data)
  - [Crypto market data](#crypto-market-data)
  - [Data download libraries](#data-download-libraries)
  - [Market data storage & infrastructure](#market-data-storage--infrastructure)
  - [Calendars & reference data](#calendars--reference-data)
  - [Excel & spreadsheet add-ins](#excel--spreadsheet-add-ins)
- [Trading Platforms & Broker APIs](#trading-platforms--broker-apis)
  - [Trading platforms](#trading-platforms)
  - [Broker & exchange APIs](#broker--exchange-apis)
  - [Broker API libraries](#broker-api-libraries)
  - [Execution, OMS & FIX](#execution-oms--fix)
- [Backtesting & Strategy Building](#backtesting--strategy-building)
  - [No-code backtesting](#no-code-backtesting)
  - [Hosted backtesting platforms](#hosted-backtesting-platforms)
  - [Backtesting frameworks](#backtesting-frameworks)
  - [Market replay & simulators](#market-replay--simulators)
  - [Research environments](#research-environments)
- [Automation & Trading Bots](#automation--trading-bots)
  - [Algo trading platforms](#algo-trading-platforms)
  - [Alert-to-order & trade copiers](#alert-to-order--trade-copiers)
  - [Crypto trading bot platforms](#crypto-trading-bot-platforms)
  - [Open-source trading bots](#open-source-trading-bots)
- [Options & Derivatives](#options--derivatives)
  - [Options analytics](#options-analytics)
  - [Options strategy builders](#options-strategy-builders)
  - [Dealer positioning & GEX](#dealer-positioning--gex)
  - [Volatility analytics](#volatility-analytics)
  - [Derivatives pricing libraries](#derivatives-pricing-libraries)
  - [Futures & commodities](#futures--commodities)
- [Portfolio & Risk](#portfolio--risk)
  - [Portfolio trackers](#portfolio-trackers)
  - [Portfolio analysis & rebalancing](#portfolio-analysis--rebalancing)
  - [Portfolio optimization libraries](#portfolio-optimization-libraries)
  - [Performance & risk analytics libraries](#performance--risk-analytics-libraries)
  - [Trading journals](#trading-journals)
  - [Position sizing & calculators](#position-sizing--calculators)
- [Quant Research Libraries](#quant-research-libraries)
  - [Factor & alpha research](#factor--alpha-research)
  - [Time series & econometrics](#time-series--econometrics)
  - [General quant toolkits](#general-quant-toolkits)
- [AI for Markets](#ai-for-markets)
  - [AI research assistants](#ai-research-assistants)
  - [Trading agents](#trading-agents)
  - [MCP servers & agent skills](#mcp-servers--agent-skills)
  - [ML & RL frameworks for trading](#ml--rl-frameworks-for-trading)
  - [Financial LLMs & NLP](#financial-llms--nlp)
- [Crypto & On-chain](#crypto--on-chain)
  - [On-chain analytics](#on-chain-analytics)
  - [Crypto portfolio trackers](#crypto-portfolio-trackers)
  - [Token research & market intelligence](#token-research--market-intelligence)
- [Tax & Reporting](#tax--reporting)
  - [Tax software](#tax-software)
- [Contributing](#contributing)
- [Disclosure](#disclosure)

## Charting & Technical Analysis

Charting platforms, order flow tools, and the libraries used to draw charts and compute indicators.

### Charting platforms

- [Alerta Chart](https://www.alertachart.com/) - Web charting for crypto, stocks, forex and commodities.
- [Barchart](https://www.barchart.com) - Multi-asset quotes, charts and screeners for stocks, futures and options.
- [ChartCrypto](https://chartcrypto.app/) - Web dashboard of live crypto charts with indicators and scanner.
- [eSignal](https://www.esignal.com) - Desktop charting with real-time data and a formula language.
- [GoCharting](https://gocharting.com) - Web charting with order flow and multi-exchange data.
- [Investing.com](https://www.investing.com) - Quotes, charts, news and an economic calendar across asset classes.
- [Kandle](https://github.com/Kernel-Hunter/kandle) - Browser charting app with backtests and an MCP server for agents.
- [MarketMilk](https://marketmilk.babypips.com) - Babypips web tool for visual analysis of currency markets.
- [MetaStock](https://www.metastock.com) - Desktop charting and system testing software.
- [MotiveWave](https://www.motivewave.com) - Cross-platform charting with order-flow analysis.
- [MultiCharts](https://www.multicharts.com) - Desktop charting and strategy development.
- [MyLinedChart](https://mylinedchart.com) - Desktop technical analysis charting app for Interactive Brokers users.
- [NinjaTrader](https://ninjatrader.com) - Multi-device futures trading platform.
- [ProRealTime](https://www.prorealtime.com) - Web charting with ProBuilder scripting and automated trading.
- [Sierra Chart](https://www.sierrachart.com) - Windows charting and trading desktop.
- [StockCharts](https://stockcharts.com) - Web charting with point-and-figure and market breadth tools.
- [Stooq](https://stooq.com) - Free quotes, charts and downloadable historical data.
- [TC2000](https://www.tc2000.com) - Stock and options charting platform.
- [Tradingsim](https://www.tradingsim.com) - Day trading simulator with historical intraday replay.
- [TradingView](https://www.tradingview.com) - Multi-market charting and script tools.
- [TrendSpider](https://trendspider.com) - Browser-based charting and strategy tools.

### Order flow & volume profile

- [Aggr.trade](https://aggr.trade) - Open-source aggregated crypto trade feed and charts.
- [ATAS](https://atas.net) - Order flow and volume analysis platform for futures and crypto.
- [Bookmap](https://bookmap.com) - Liquidity heatmap and order-flow charts.
- [Exocharts](https://exocharts.com) - Crypto and futures order-flow charting.
- [Jigsaw Trading](https://www.jigsawtrading.com) - Depth-of-market and order-flow tools for futures traders.
- [orderflow](https://github.com/tiagosiebler/orderflow) - JavaScript aggregator building footprint candles from exchange websocket trades.
- [Quantower](https://www.quantower.com) - Multi-broker trading platform with volume analysis tools.
- [Swiftedge](https://swiftedge.uk/) - Browser order flow charts with heatmap, footprint and volume profile.
- [TradingLite](https://tradinglite.com) - Crypto order-book heatmaps and footprint charts.
- [VisualHFT](https://visualhft.com/docs/) - Windows desktop app for live crypto order book analysis, written in C#.
- [VolFix](https://volfix.net) - Volume and cluster analysis platform for futures.

### TradingView & Pine Script

- [create-lwc-plugin](https://www.npmjs.com/package/create-lwc-plugin) - NPM scaffolding tool for TradingView Lightweight Charts plugins.
- [LuxAlgo](https://www.luxalgo.com) - Indicator, screener and backtesting toolkits built around TradingView.
- [OpenPineScript](https://github.com/be-thomas/OpenPineScript) - Open-source Pine Script compiler and runtime for local backtests.
- [Pineify](https://pineify.app/) - AI assistant for writing Pine Script, MQL5 and cTrader strategies.
- [PineTS](https://github.com/LuxAlgo/PineTS) - Transpiler and runtime executing Pine Script in Node.js and browsers.
- [TradingView Widgets](https://fr.tradingview.com/widget/) - Embeddable TradingView chart and quote widgets for websites.

### Charting libraries

- [amCharts Stock Chart](http://www.amcharts.com/stock-chart/) - JavaScript library for interactive stock charts.
- [btplotting](https://github.com/happydasch/btplotting) - Plotting for backtrader backtests, optimizations and live data.
- [DXcharts Lite](https://github.com/devexperts/dxcharts-lite) - JavaScript financial charting library drawing on HTML5 canvas.
- [finplot](https://github.com/highfestiva/finplot) - Python library for interactive financial charts.
- [Highcharts Stock](https://www.highcharts.com/blog/products/stock/) - Commercial JavaScript library for stock and timeline charts.
- [JCStockGraph](https://github.com/jconst/JCStockGraph) - Objective-C component for showing stock price history in iOS apps.
- [KLineChart](https://github.com/klinecharts/KLineChart/) - Customizable lightweight candlestick charting library for the web.
- [Lightweight Charts](https://github.com/tradingview/lightweight-charts) - TradingView's open-source HTML5 library for financial charts.
- [LightweightCharts.jl](https://github.com/bhftbootcamp/LightweightCharts.jl) - Julia wrapper for TradingView Lightweight Charts.
- [market-analy](https://github.com/maread99/market_analy) - Python interactive market analysis charts built on bqplot.
- [mplfinance](https://github.com/matplotlib/mplfinance) - Python financial chart plotting built on matplotlib.
- [TradeCanvas](https://github.com/bonguynvan/tradecanvas) - TypeScript web charting library with indicators, drawing tools and replay.
- [TradeX Chart](https://github.com/tradex-app/TradeX-chart) - Vanilla JavaScript trading chart library with mobile support.
- [TradingVue.js](https://github.com/tvjsx/trading-vue-js) - Vue.js charting library for trading applications.

### Technical indicator libraries

- [bta-lib](https://github.com/mementum/bta-lib) - Python pandas technical analysis library for backtesting.
- [czsc](https://github.com/waditu/czsc) - Python technical analysis toolkit based on Chan theory.
- [Funcat](https://github.com/cedricporter/funcat) - Python port of Tongdaxin formula syntax for technical analysis.
- [go-talib](https://github.com/markcheno/go-talib) - TA-Lib technical indicators reimplemented natively in Go.
- [go-tart](https://github.com/iamjinlei/go-tart) - Go technical indicator library with streaming updates.
- [IndicatorGo](https://github.com/cinar/indicator) - Go technical indicators, strategies and backtesting.
- [Indicators.jl](https://github.com/JTAmos/Indicators.jl) - Julia technical analysis indicators for financial market data.
- [IndicatorTS](https://github.com/cinar/indicatorts) - TypeScript stock indicators, strategies and backtesting.
- [kand](https://github.com/kand-ta/kand) - Rust technical analysis library with Python and WASM bindings.
- [MarketTechnicals.jl](https://github.com/JuliaQuant/MarketTechnicals.jl) - Julia technical analysis of financial time series.
- [pandas-ta](https://pypi.org/project/pandas-ta/) - Python technical analysis indicator library built on pandas.
- [pandas-ta-classic](https://github.com/xgboosted/pandas-ta-classic) - Community fork of pandas-ta for indicators and candlestick patterns.
- [pandas_talib](https://github.com/femtotrader/pandas_talib) - Technical analysis indicators implemented with Python pandas.
- [pyti](https://github.com/kylejusticemagnuson/pyti) - Python library of financial technical indicators.
- [SlidingFeatures](https://github.com/MathisWellmann/sliding_features-rs) - Rust chainable sliding windows for technical analysis.
- [streaming_indicators](https://github.com/mr-easy/streaming_indicators) - Python technical indicators computed on streaming data.
- [ta](https://github.com/bukosabino/ta) - Python technical analysis library built on pandas.
- [TA-Lib](https://ta-lib.org) - Technical analysis library with indicators and candlestick pattern recognition.
- [TA-Lib Python](https://github.com/mrjbq7/ta-lib) - Python wrapper for the TA-Lib technical analysis library.
- [ta-lib-rust](https://github.com/CLevasseur/ta-lib-rust) - Rust wrapper for the TA-Lib library.
- [ta-rs](https://github.com/greyblake/ta-rs) - Technical indicator library written in Rust.
- [ta4j](https://github.com/ta4j/ta4j) - Java library for technical analysis and strategy evaluation.
- [TALib.jl](https://github.com/femtotrader/TALib.jl) - Julia wrapper for TA-Lib.
- [talipp](https://github.com/nardew/talipp) - Python library for incrementally updated technical indicators.
- [TechAn](https://github.com/sdcoffey/techan) - Go library for technical analysis indicators and strategy building.
- [TradeAggregation](https://github.com/MathisWellmann/trade_aggregation-rs) - Rust aggregation of trades into information-driven candles.
- [TTR](https://github.com/joshuaulrich/TTR) - R package for technical trading rules and indicators.
- [Tulip Indicators](https://github.com/TulipCharts/tulipindicators) - C library of technical analysis indicator functions.
- [tulipnode](https://github.com/TulipCharts/tulipnode) - Node.js wrapper for the Tulip Indicators technical analysis library.
- [Tulipy](https://github.com/cirla/tulipy) - Python bindings for the Tulip Indicators technical analysis library.
- [Wickra](https://github.com/wickra-lib/wickra) - Streaming technical analysis library with a Rust core and multiple bindings.

## Screeners & Scanners

Tools that filter markets for setups.

### Stock screeners

- [AlphaSift](https://github.com/ZhuLinsen/alphasift) - Multi-market quant stock screener with walk-forward replay and MCP.
- [ChartMill](https://www.chartmill.com) - Technical and fundamental stock screener with charts.
- [CNBC Stock Screener](https://www.cnbc.com/pro-stock-screener/) - US stock screener included in the CNBC Pro subscription.
- [CompaniesMarketCap](https://companiesmarketcap.com/) - Company rankings and financial data.
- [Deepvue](https://deepvue.com) - Stock screening and charting for growth traders.
- [Finviz](https://finviz.com) - Stock screener with heat maps, charts and news.
- [finvizfinance](https://github.com/lit26/finvizfinance) - Python library for Finviz screener, fundamentals and insider data.
- [InvesTool](https://github.com/axiaoxin-com/investool) - Go tool for fundamental stock screening and fund analysis.
- [Katana](https://katanascreener.com) - Japanese stock screener built on EDINET filings.
- [Magic Formula Investing](https://www.magicformulainvesting.com) - Screener for Joel Greenblatt's magic formula.
- [Market Posture Daily](https://marketpd.com) - Daily trend, momentum and correlation analytics for stocks and crypto.
- [MarketInOut](https://www.marketinout.com/) - Global stock screening and strategy backtesting.
- [MarketSurge](https://marketsurge.investors.com/) - Stock charting and research platform.
- [Old School Value](https://www.oldschoolvalue.com) - Value-investing stock grader and screener.
- [PKScreener](https://github.com/pkjmesra/PKScreener) - Python screener for breakouts and consolidations on NSE stocks.
- [Screener.in](https://www.screener.in) - Indian stock screening and company research.
- [Sequoia](https://github.com/sngyai/Sequoia#sequoia%E9%80%89%E8%82%A1%E7%B3%BB%E7%BB%9F) - Python screener for China A-shares using technical patterns.
- [SHORTLIST](https://github.com/zc6503204-collab/stock-strategy-dashboard) - Local macOS workbench for screening US and China A-share stocks.
- [Stock Rover](https://www.stockrover.com) - Fundamental stock screening and portfolio research.
- [Ticker Nerd](https://tickernerd.com/) - Rules-based U.S. stock research.
- [Uncle Stock](https://www.unclestock.com) - Global fundamental stock screener with backtesting.
- [Wave Radar](https://waveradar.us) - Technical signal scanner for US, China and Hong Kong stocks.
- [Zacks](https://www.zacks.com) - Earnings-estimate based stock ranks and screens.

### Real-time momentum scanners

- [Benzinga Pro](https://www.benzinga.com/pro) - Real-time news feed, squawk and stock scanner.
- [Day Trade Dash](https://warriortrading.com/) - Stock day-trading scanners and short-interval charts.
- [MOMO](https://www.mometic.com) - Real-time momentum stock discovery scanner.
- [Scanz](https://scanz.com) - Real-time stock scanner for intraday setups.
- [StocksToTrade](https://stockstotrade.com/) - Stock scanners with desktop trading tools.
- [Trade Ideas](https://www.trade-ideas.com) - Real-time stock scanning and AI signals.
- [TradeZero ZeroPro](https://tradezero.com) - Broker platform with real-time scanning and short locates.

### Options flow & unusual activity

- [BlackBoxStocks](https://blackboxstocks.com/) - Real-time options flow and dark pool scanner.
- [Cheddar Flow](https://www.cheddarflow.com) - Options order flow and dark pool tracker.
- [FlowAlgo](https://www.flowalgo.com) - Real-time options flow and dark pool prints.
- [InsiderFinance](https://insiderfinance.io/) - Options-flow scanner with dealer gamma levels.
- [Market Chameleon](https://marketchameleon.com) - Options activity, earnings and volatility screens.
- [Option Samurai](https://optionsamurai.com) - Live options scanning and strategy analysis.
- [OptionSonar](https://optionsonar.com) - Unusual options activity scanner.
- [Quant Data](https://quantdata.us) - Real-time options flow, dark pool and gamma data.
- [Tradytics](https://tradytics.com/) - Options flow and market positioning analytics.
- [Unusual Flow](https://unusualflow.com/) - Options flow, dark pool, and exposure scanner.
- [Unusual Whales](https://unusualwhales.com) - Options-flow and dealer-positioning data platform.

### ETF & fund screeners

- [ETF Database](https://etfdb.com) - ETF screener, categories and holdings data.
- [ETF Research Center](https://www.etfrc.com/) - ETF fundamentals and portfolio analysis.
- [ETF.com](https://www.etf.com) - ETF screener, fund reports and comparison tools.
- [justETF](https://www.justetf.com) - ETF screener and portfolio builder for European investors.
- [Trackinsight](https://www.trackinsight.com) - Global ETF screener and analytics.
- [VettaFi](https://www.vettafi.com) - ETF data, indexes and research.

### Crypto screeners

- [altFINS](https://altfins.com) - Crypto screener with technical pattern signals.
- [ChartScout](https://chartscout.io) - Detects chart patterns on crypto markets and sends alerts.
- [Coin360](https://coin360.com/) - Heatmap of cryptocurrency prices, market caps and volumes.
- [Coinalyze](https://coinalyze.net) - Crypto futures open interest, funding and liquidation charts.
- [CoinBeacon](https://coinbeacon.io) - Crypto market alerts, screeners, funding rate and liquidation boards.
- [CoinGecko](https://www.coingecko.com) - Crypto prices, market data and a public API.
- [Coinglass](https://www.coinglass.com) - Crypto derivatives data: funding, open interest and liquidations.
- [CoinMarketCap](https://coinmarketcap.com) - Crypto prices, market caps and exchange rankings.
- [Coinugget](https://coinugget.com) - Crypto dashboard for RSI, price action and volume spikes.
- [Crypto Price Alerts Bot](https://crypto-alerts-bot.pages.dev/) - Telegram bot for crypto price level and percentage move alerts.
- [crypto-signal](https://github.com/CryptoSignal/crypto-signal) - Python bot sending crypto technical analysis signals and alerts.
- [CryptoQuant](https://cryptoquant.com) - On-chain and exchange-flow data for crypto markets.
- [DEX Screener](https://dexscreener.com) - Real-time charts and screens for decentralised exchange pairs.
- [DEXTools](https://www.dextools.io) - Trading charts and pair explorer for decentralised exchanges.
- [Hunt4Coin](https://hunt4coin.com/) - Crypto charts, screener, alerts and paper trading on the web.
- [MoneyMarket365](https://moneymarket365.com/) - Crypto, equity and commodity prices with AI-ranked market news.
- [PerpHQ](https://perphq.com/en) - Compares perpetual funding rates, spreads and fees across crypto exchanges.
- [PerpScreen](https://perpscreen.com/en/) - Screener for perpetual futures movers, funding, open interest and liquidations.

## Research & Fundamentals

Company research, financial statements, filings, estimates and macro data.

### Stock research platforms

- [Agent Toolbelt](https://www.agenttoolbelt.live) - API for stock research and portfolio review.
- [Alpha Spread](https://www.alphaspread.com) - Intrinsic value estimates and DCF models for stocks.
- [Bloomberg Terminal](https://www.bloomberg.com/professional/products/bloomberg-terminal/) - Professional market data, news and analytics terminal.
- [Chaikin Analytics](https://www.chaikinanalytics.com/) - Stock research with Power Gauge ratings.
- [Earnings Whispers](https://www.earningswhispers.com) - Earnings expectations and post-report signals.
- [FactSet](https://www.factset.com/) - Institutional financial data and research platform.
- [Finbox](https://finbox.com) - Fair value models and investment research data.
- [Finchat](https://finchat.io) - AI chat over company financials and filings.
- [Fiscal.ai](https://fiscal.ai) - Company financials, KPIs and charts for fundamental investors.
- [Gloom](https://gloom.sh) - Open-source finance terminal for quotes, charts, news and filings.
- [Google Finance](https://www.google.com/finance/) - Google’s multi-asset market data.
- [GuruFocus](https://www.gurufocus.com) - Value-investing research, guru portfolios and screeners.
- [Koyfin](https://www.koyfin.com) - Global equity research and portfolio analytics.
- [LSEG Workspace](https://www.lseg.com/en/data-analytics/products/workspace) - Professional financial data and analytics desktop.
- [Macrotrends](https://www.macrotrends.net) - Long-term historical charts of financials and prices.
- [MarketWatch](https://www.marketwatch.com) - Market news, quotes and personal finance coverage.
- [Moomoo](https://www.moomoo.com) - Trading app with quotes, charts and research tools.
- [Morningstar](https://www.morningstar.com) - Fund and stock research with analyst ratings.
- [OpenStock](https://github.com/Open-Dev-Society/OpenStock) - Open-source stock market app with prices, alerts and company insights.
- [Quartr](https://quartr.com) - Earnings calls, transcripts and slide decks.
- [S&P Capital IQ](https://www.spglobal.com/market-intelligence/en/solutions/products/sp-capital-iq-pro) - Institutional company and market intelligence platform.
- [Seeking Alpha](https://seekingalpha.com) - Stock analysis, ratings and investor news.
- [SPZCO](https://spzco.com) - Stock research terminal with screening, 13F holdings and insider trades.
- [Stock Analysis](https://stockanalysis.com) - Global stock research and portfolio tracking.
- [Stock Unlock](https://stockunlock.com/) - Stock research and portfolio tracking.
- [Stockopedia](https://www.stockopedia.com) - Stock rankings and screens for UK and global equities.
- [Teses da Bolsa](https://tesesdabolsa.com) - Brazilian stock and real estate fund analysis with valuations.
- [TIKR](https://www.tikr.com) - Global stock research and valuation terminal.
- [TipRanks](https://www.tipranks.com) - Analyst ratings, insider trades and stock scores.
- [Trading Terminal](https://www.tradingterminal.com) - US stock dashboard with news, calendar, heatmap, insider trades and scanners.
- [Validea](https://www.validea.com/) - AI-driven stock and ETF research models.
- [Value Line](https://www.valueline.com) - Independent equity research reports and rankings.
- [ValuEdge](https://valuedge.app) - Stock research platform with intrinsic value estimates and MCP server.
- [VectorVest](https://www.vectorvest.com/) - Stock ratings and market-timing research.
- [WallStreetZen](https://www.wallstreetzen.com) - Stock research with analyst tracking.
- [Webb Database](https://webb-database.com/) - Searchable Hong Kong listed company and regulatory public datasets.
- [Wisesheets](https://www.wisesheets.io) - Stock data add-in for Excel and Google Sheets.
- [Yahoo Finance](https://finance.yahoo.com/) - Market research and portfolio tracking.
- [YCharts](https://ycharts.com/) - Investment research and advisor proposal platform.

### Financials & valuation

- [edgar-geo-revenue](https://pypi.org/project/edgar-geo-revenue/) - Python tool extracting geographic revenue from SEC 10-K filings.
- [Fair Value Calculator](https://www.fairvalue-calculator.com/) - Web-based stock fair value estimates from multiple valuation models.
- [FAST Graphs](https://fastgraphs.com/) - Fundamental valuation charts with analyst estimates.
- [FinanceToolkit](https://github.com/JerBouma/FinanceToolkit) - Python toolkit computing financial ratios, indicators and risk metrics.
- [Intrinsic-Value-Calculator](https://github.com/akashaero/Intrinsic-Value-Calculator) - Python discounted cash flow tool for estimating stock fair value.
- [ROIC.ai](https://www.roic.ai/) - Financial statements and market data API.
- [StockCheck](https://www.getstockcheck.com/en) - Stock health checks, accounting red flags and historical valuation percentiles.
- [ValueInvest](https://github.com/wangzhe3224/valueinvest) - Python library for stock valuation with Graham, DCF and DDM.
- [ValueInvesting.io](https://valueinvesting.io/) - Global stock valuation and filings research.

### Filings, insiders & ownership

- [13F Insight](https://13finsight.com/) - Tracker for institutional 13F holdings and position changes.
- [13F.info](https://13f.info) - Browser for institutional 13F filings.
- [AlphaYou](https://alphayou.net) - Research app and API for insider trades, 13F holdings and filings.
- [Arelle](https://github.com/Arelle/Arelle) - XBRL and iXBRL processor and validator written in Python.
- [BamSEC](https://www.bamsec.com) - SEC filings and transcripts search for analysts.
- [Capitol Trades](https://www.capitoltrades.com) - Tracker for stock trades by US politicians.
- [CongressionalStockBrain](https://congressionalstockbrain.com) - Tracks and scores US lawmaker stock trade disclosures.
- [datamule-python](https://github.com/john-friedman/datamule-python) - Python package for working with SEC filing data.
- [Dataroma](https://www.dataroma.com/) - Superinvestor holdings and insider filings.
- [Disclosed Capitol](https://www.disclosedcapitol.com/trades) - US congressional trade disclosures with politician profiles and statistics.
- [Earnings Feed](https://earningsfeed.com/api) - API for SEC filings, insider transactions and institutional holdings.
- [edgar-traps](https://pypi.org/project/edgar-traps/) - Python checks for silent errors in SEC filing data.
- [edgartools](https://github.com/dgunning/edgartools) - Python library for SEC EDGAR filings, XBRL financials and holdings.
- [Edgrapi](https://edgrapi.com) - REST and MCP service for SEC filings, insider and institutional data.
- [FilingFirehose](https://filingfirehose.com) - SEC EDGAR API with classified 8-Ks and activist stake filings.
- [FilingPulse](https://filingpulse.io) - Real-time SEC filings as JSON via REST, webhooks and MCP.
- [filingrail-mcp](https://pypi.org/project/filingrail-mcp/) - MCP server and Python SDK for SEC filing data.
- [Filings Flow](https://filingsflow.com) - Web app for researching institutional 13F holdings and changes.
- [Fintel](https://fintel.io) - Institutional ownership, short interest and insider data.
- [HedgeFollow](https://hedgefollow.com/) - Fund, insider, and Congress trade tracking.
- [Insider Alerts](https://insideralerts.io/) - SEC Form 4 insider trading alerts with watchlists and Telegram notifications.
- [Insider Monkey](https://www.insidermonkey.com) - Hedge fund holdings and insider trading data.
- [InsiderScreener](https://www.insiderscreener.com/) - Global insider transaction research.
- [Last10K](https://last10k.com) - SEC filing reader with change highlighting.
- [OpenInsider](http://openinsider.com) - SEC insider-trade screening and filing lists.
- [openinsiderData](https://github.com/sd3v/openinsiderData) - Python tool for bulk export of OpenInsider insider transaction data.
- [PortfolioSavvy](https://portfoliosavvy.com/) - Web app for 13F portfolios, insider activity and ownership filings.
- [py-xbrl](https://github.com/manusimidt/py-xbrl) - Python parser for XBRL and Inline XBRL filings.
- [python-edgar](https://github.com/edgarminers/python-edgar) - Python tool for building a local index of SEC filings.
- [python-xbrl](https://github.com/greedo/python-xbrl) - Lightweight Python library for parsing XBRL filings.
- [SEC EDGAR](https://www.sec.gov/edgar/search/) - Official full-text search of SEC company filings.
- [SEC EDGAR Data APIs](https://data.sec.gov/) - Official SEC APIs for filing history and XBRL financial data.
- [sec-api](https://github.com/janlukasschroeder/sec-api-python) - Python client for searching and extracting SEC EDGAR filings.
- [sec-api.io](https://sec-api.io) - API for searching and parsing SEC EDGAR filings.
- [sec-downloader](https://github.com/Elijas/sec-downloader) - Python library for downloading selected documents from SEC filings.
- [sec-edgar-downloader](https://github.com/jadchaar/sec-edgar-downloader) - Python package for bulk downloading SEC EDGAR filings.
- [SECForm4](https://www.secform4.com) - Insider trading filings tracker.
- [secfsdstools](https://github.com/HansjoergW/sec-fincancial-statement-data-set) - Python tools for analyzing SEC bulk financial statement data sets.
- [Senate Stock Watcher Data](https://github.com/timothycarambat/senate-stock-watcher-data) - Historical dataset of stock trades disclosed by US senators.
- [Stockcircle](https://stockcircle.com/) - Web app following well-known investors' portfolios, insider and Congress trades.
- [Stockzoa](https://stockzoa.com/) - 13F filing and fund-holding tracker.
- [Valuesider](https://valuesider.com) - Web tool tracking superinvestor portfolios from 13F filings.
- [VertData](https://vertdata.com) - Tracker for congressional, insider and institutional trading disclosures.
- [WhaleWisdom](https://whalewisdom.com/) - SEC filing and institutional holdings research.

### Earnings & transcripts

- [AlphaOSINT Earnings Call Transcript API](https://alphaosint.com/sources/earnings-call-transcript-api-sec-8-k-filings-parser-monitor/) - API for speaker-tagged earnings call transcripts and parsed 8-K filings.
- [Earnings Call Transcript API](https://apify.com/johnvc/earnings-call-transcript-api) - Apify API returning US earnings call transcripts and 8-K filings.
- [Earnings Hub](https://earningshub.com/) - Stock earnings calls and filing research.
- [EarningsCall](https://earningscall.biz) - Earnings call transcripts, audio, slides and calendar with API.
- [Estimize](https://www.estimize.com) - Crowdsourced earnings and revenue estimates.
- [MarketBeat](https://www.marketbeat.com) - Analyst ratings, earnings and dividend calendars.
- [Visible Alpha](https://visiblealpha.com) - Detailed consensus estimates from broker models.

### Macro & economic data

- [Atlanta Fed GDPNow](https://www.atlantafed.org/cqer/research/gdpnow) - Running estimate of current-quarter US GDP growth.
- [Bank of England](https://www.bankofengland.co.uk) - Official UK monetary policy decisions and economic statistics.
- [Bank of Japan](https://www.boj.or.jp/en/index.htm) - Official Japanese monetary policy releases and time-series statistics.
- [CIF](https://github.com/LenkaV/CIF) - Python package for composite economic indicators.
- [CME FedWatch](https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html) - Fed rate-change probabilities implied by futures.
- [DBnomics](https://db.nomics.world) - Aggregator of public economic datasets.
- [ECB Statistics](https://www.ecb.europa.eu) - Official euro area statistics, rates and exchange reference data.
- [Econoday](https://www.econoday.com) - Economic event calendar and reports.
- [Federal Reserve Board](https://www.federalreserve.gov) - Official US central bank releases, rates and statistical data.
- [fedfred](https://nikhilxsunder.github.io/fedfred/) - Python client for FRED and GeoFRED economic data.
- [Forex Factory](https://www.forexfactory.com) - Economic calendar and forum for forex traders.
- [FRB](https://github.com/avelkoski/FRB) - Python client for the FRED economic data API.
- [FRED](https://fred.stlouisfed.org) - Economic time series database from the St. Louis Fed.
- [fredApi](https://github.com/Rleahy22/fredApi) - JavaScript wrapper for the FRED economic data API.
- [FredR](https://github.com/jcizel/FredR) - R interface to the FRED economic data API.
- [FXMacroData](https://fxmacrodata.com/) - Macroeconomic release and central bank data API for currencies.
- [goMacro.ai](https://gomacro.ai) - AI economic calendar with scenario analysis for macro data releases.
- [Invokely](https://invokely.ai/) - MCP and REST API for official macroeconomic indicators with citations.
- [MacroDial](https://macrodial.org/) - Daily US macro conditions brief with a read-only MCP server.
- [MacroMicro](https://en.macromicro.me) - Macro charts and economic cycle dashboards.
- [OECD Data Explorer](https://data-explorer.oecd.org) - Economic statistics for OECD countries.
- [pandaSDMX](https://github.com/dr-leo/pandaSDMX) - Python client for SDMX statistical data from central banks and agencies.
- [python-bcb](https://github.com/wilsonfreitas/python-bcb) - Python interface to Brazilian Central Bank data services.
- [rbcb](https://github.com/wilsonfreitas/rbcb) - R interface to Brazilian Central Bank web services.
- [Trading Economics](https://tradingeconomics.com) - Economic indicators, forecasts and calendar for 196 countries.
- [World Bank Open Data](https://data.worldbank.org) - Free global development and economic indicators.

## News & Market Intelligence

News, sentiment and alternative data.

### News feeds & terminals

- [AlphaAI](https://alphai.io/developers) - Ticker-scored financial news and SEC insider data via API and MCP.
- [Bloomberg](https://www.bloomberg.com) - Financial news and market data service with professional terminal.
- [Bloomberg Terminal](https://professional.bloomberg.com/) - Multi-asset market data and trading terminal.
- [Briefing.com](https://www.briefing.com) - Live market commentary and analysis.
- [Fey](https://fey.com) - Market research app with real-time summaries.
- [FinancialJuice](https://www.financialjuice.com) - Real-time market headlines and audio squawk.
- [FinHot](https://finhot.wangdada8208.xyz/en/agent) - Chinese and English financial news and hot-topic API for agents.
- [Finterm](https://finterm.xyz) - Financial terminal in the browser, operated mainly by keyboard.
- [Godel Terminal](https://godelterminal.com) - Keyboard-driven market terminal in the browser.
- [LSEG Data & Analytics](https://www.lseg.com/en/data-analytics) - Institutional market data terminals and APIs, formerly Refinitiv.
- [Newsquawk](https://newsquawk.com) - Real-time audio news for traders.
- [OpenBB Workspace](https://openbb.co) - Customisable investment research workspace.
- [Reuters](https://www.reuters.com/markets/) - Global markets news coverage.
- [RTPR](https://rtpr.io) - Feed of company press releases from major newswires.
- [The Fly](https://thefly.com) - Real-time headline feed on stocks and analyst calls.
- [TradeTheNews](https://www.tradethenews.com) - Real-time audio squawk and headline service.

### Sentiment & social data

- [AAII Sentiment Survey](https://www.aaii.com/sentimentsurvey) - Weekly survey of individual investor sentiment.
- [Adanos Sentiment API](https://adanos.org/) - Stock and crypto sentiment API built from social and news sources.
- [ApeWisdom](https://apewisdom.io) - Tracker of stocks most mentioned on Reddit.
- [Asset News Sentiment Analyzer](https://github.com/KVignesh122/AssetNewsSentimentAnalyzer) - Python package using GPT models for asset news sentiment reports.
- [AssetFeed](https://assetfeed.com) - API that classifies financial social posts by asset, event and direction.
- [CNN Fear & Greed Index](https://www.cnn.com/markets/fear-and-greed) - Composite gauge of US stock market sentiment.
- [Fear & Greed Index Bot](https://top.gg/bot/1125794469829169253) - Discord bot showing the Crypto Fear and Greed Index.
- [FinSignals](https://finsignals.ai) - API classifying financial text for sentiment and relevance.
- [FXNewsBias](https://fxnewsbias.com) - News sentiment scores API for currencies, forex pairs and commodities.
- [Lava](https://lava.ai-dolphin.com/subscribe) - Read-only API for China A-share news heat by stock and sector.
- [LunarCrush](https://lunarcrush.com) - Social activity metrics for crypto and stocks.
- [Reddit WallstreetBets API](https://tradestie.com/apps/reddit/api/) - API for WallStreetBets ticker mentions and sentiment.
- [Santiment](https://santiment.net) - Crypto on-chain, social and development metrics.
- [SentimenTrader](https://sentimentrader.com) - Sentiment and breadth indicators with backtests.
- [Shingou](https://shingou.io) - Hourly crypto news sentiment and market event data API.
- [StockTwits](https://stocktwits.com) - Social network with per-ticker message streams.
- [Swaggy Stocks](https://swaggystocks.com) - Reddit ticker sentiment tracker.
- [Trifecta Fear Gauge](https://trifectasignals.com/fear-gauge) - Daily US stock market fear and greed gauge with JSON feed.

### Alternative data

- [1322](https://1322.io/docs) - Real-time feeds of new posts from chosen social media accounts.
- [AltIndex](https://altindex.com/) - Alternative-data stock signals and portfolio scoring.
- [Bloomberg Second Measure](https://secondmeasure.com/) - Consumer spending analytics built from aggregated purchase transaction data.
- [Eagle Alpha](https://www.eaglealpha.com) - Alternative data marketplace and advisory.
- [Glitchbound Hiring Trends](https://glitchbound-jobs.pages.dev/hiring-trends/) - Job posting trends by US stock ticker, sourced from company career sites.
- [Kpler](https://www.kpler.com/) - Commodity flow and vessel tracking data for energy and shipping markets.
- [Nasdaq Data Link](https://data.nasdaq.com) - Marketplace for financial and alternative datasets.
- [Neudata](https://www.neudata.co) - Alternative data scouting and research.
- [ORTEX](https://ortex.com/) - Alternative market data with API access.
- [Quiver Quantitative](https://www.quiverquant.com) - Ticker-mapped alternative data and research API.
- [Quiver Quantitative Python API](https://github.com/Quiver-Quantitative/python-api) - Python client for Quiver alternative data such as congressional trading.
- [Similarweb](https://www.similarweb.com) - Web traffic estimates used as alternative data.
- [Thinknum](https://www.thinknum.com) - Web-scraped company datasets for investors.
- [Trends MCP](https://www.trendsmcp.ai/) - Search, social and news trend data for alternative data research.
- [Wiseek Filing Impact](https://wiseek.ai/datasets/) - Datasets linking SEC filing importance scores to next-day stock moves.
- [YipitData](https://www.yipitdata.com) - Alternative data research on public and private companies.

## Market Data

Data vendors, APIs and the libraries that download and store market data.

### Market data APIs & vendors

- [Algoseek](https://www.algoseek.com) - Institutional historical intraday and tick data.
- [AllRatesToday](https://allratestoday.com/docs/) - REST API for live and historical currency exchange rates.
- [Alpha Vantage](https://www.alphavantage.co) - Free and paid APIs for stocks, forex, crypto and indicators.
- [AxionQuant](https://axionquant.com) - Financial data API for quantitative research.
- [Bloomberg API](https://www.bloomberglabs.com/api/libraries/) - Programming libraries for accessing Bloomberg market data.
- [brapi.dev](https://brapi.dev/) - Brazilian stock market data API.
- [Cambio Uruguay](https://cambio-uruguay.com) - Public API for Uruguayan retail exchange rates and history.
- [Cboe DataShop](https://datashop.cboe.com) - Historical options, equities and volatility datasets from Cboe.
- [CSI Data](https://www.csidata.com) - End-of-day futures and stock data.
- [Databento](https://databento.com) - Market data APIs for quantitative research.
- [Dukascopy Historical Data](https://www.dukascopy.com/swiss/english/marketwatch/historical/) - Free historical forex tick data.
- [dxFeed](https://dxfeed.com) - Institutional market data feeds and APIs.
- [EODHD](https://eodhd.com) - Global market data APIs for quant research.
- [Eulerpool](https://eulerpool.com/financial-data-api) - Financial data API for equities, fundamentals, macro, crypto and FX.
- [Financial Data](https://financialdata.net/) - API for stock market and other financial data.
- [Financial Modeling Prep](https://site.financialmodelingprep.com) - Structured multi-market financial data API.
- [Finnhub](https://finnhub.io) - Market data API with deep tick history.
- [Firecrawl Alexandria Finance](https://alexandria.firecrawl.dev/categories/finance?utm_source=awesome-quant&utm_medium=integration) - Filings, macro and fundamentals data access for AI agents.
- [FirstRate Data](https://firstratedata.com) - Historical intraday data files for stocks, futures and forex.
- [HistData](https://www.histdata.com) - Free one-minute forex history downloads.
- [Hundsun API](https://open.hscloud.cn/cloud/open/apilibrary/queryLibraryMenu.html?parent_id=100313&menu_id=100307) - Commercial financial data APIs from Hundsun for Chinese markets.
- [Intrinio](https://intrinio.com) - Financial data APIs for equities, options and fundamentals.
- [IQFeed](https://www.iqfeed.net) - Low-latency real-time tick data feed.
- [Kibot](https://www.kibot.com) - Historical intraday data for stocks, ETFs and futures.
- [Korea Stock Data](https://aikstockdata.com/) - Korean stock closing prices, filings and earnings as JSON and CSV.
- [Korean Market Data](https://kexportstars.com/tools/) - Korean investor flow and sector index datasets in English.
- [London Strategic Edge](https://londonstrategicedge.com/data/) - Market and economic data downloads and databank.
- [Marketstack](https://marketstack.com) - REST API for global end-of-day and intraday stock data.
- [Massive](https://massive.com) - Real-time and historical market data APIs, formerly Polygon.io.
- [Norgate Data](https://norgatedata.com) - Survivorship-bias-free end-of-day stock and futures data.
- [OANDA API](https://developer.oanda.com) - Forex and CFD pricing and trading API.
- [QuoteMedia](https://www.quotemedia.com) - Market data feeds and embeddable financial widgets.
- [RealMarketAPI](https://realmarketapi.com/en-US) - Real-time and historical prices for metals, forex, crypto and stocks.
- [RESSET](http://www.resset.cn/) - Commercial Chinese financial database for research.
- [SiftingIO](https://sifting.io) - REST and WebSocket market data for stocks, forex and crypto.
- [Stockdata.org](https://www.stockdata.org) - Stock quotes and news API.
- [Tick Data](https://www.tickdata.com) - Institutional historical tick data.
- [TickerLayer](https://tickerlayer.com) - Indicative multi-asset market data through REST, WebSocket and MCP.
- [Tiingo](https://www.tiingo.com) - Multi-asset financial data API.
- [Tradier Market Data](https://documentation.tradier.com/brokerage-api) - Equity and options quotes API from Tradier.
- [TrueFX](https://www.truefx.com) - Free historical and streaming forex tick data.
- [Twelve Data](https://twelvedata.com) - Multi-asset market data APIs and streams.
- [UniRateAPI](https://unirateapi.com) - API for currency exchange rates and conversion.
- [ValueRay](https://www.valueray.com/api) - Technical, quantitative and sentiment data API for stocks and ETFs.
- [Yahoo Finance Turbo](https://apiwren.com/yahoo-finance-api) - RapidAPI service for Yahoo Finance quotes, fundamentals and options data.

### Fundamentals data APIs

- [bolsai](https://usebolsai.com) - API for Brazilian stock and real estate fund data.
- [Dados B3](https://dadosb3.com) - Brazilian company and real estate fund fundamentals API.
- [EDINET DB](https://edinetdb.com/) - API and MCP server for Japanese company financial statements.
- [Equibles](https://equibles.com/mcp) - Point-in-time US stock fundamentals and SEC filings data via REST and MCP.
- [Financial Datasets](https://www.financialdatasets.ai) - Stock fundamentals and filings data API.
- [Fonrex](https://fonrex.io) - Self-hosted API for prices, fundamentals and valuation of European and US stocks.
- [Fundamental Analysis Data](https://www.sec.gov/dera/data/financial-statement-data-sets) - SEC bulk financial statement datasets.
- [Morningstar Developer](https://developer.morningstar.com) - APIs for Morningstar equity and fund data, research and ratings.
- [SECfinAPI](https://www.secfinapi.com) - Standardized SEC EDGAR financial statements and ratios through REST and MCP.
- [Sharadar](https://data.nasdaq.com/publishers/SHARADAR) - US equity fundamentals and price datasets.
- [SimFin](https://www.simfin.com) - Fundamental data API and bulk downloads.
- [StockAInsights](https://stockainsights.com) - Financial statements API extracted from SEC filings with AI.
- [Tradevo Data](https://tradevodata.com) - Point-in-time US equity fundamentals API sourced from SEC filings.

### Options data

- [deribit_data_collector](https://github.com/schepal/deribit_data_collector) - Python collector of Deribit Bitcoin and Ether option chain snapshots.
- [Historical Option Data](https://www.historicaloptiondata.com) - End-of-day historical options data files.
- [Market Data App](https://www.marketdata.app) - Stock and options data API with spreadsheet add-ins.
- [OptionMetrics](https://optionmetrics.com) - Historical options and implied volatility database.
- [OptionsDX](https://www.optionsdx.com) - Free historical option chain downloads.
- [ThetaData](https://www.thetadata.net) - Real-time and historical options data API.

### Crypto market data

- [0xArchive](https://0xarchive.io) - APIs for live and past Hyperliquid and Lighter market data.
- [aio-kraken-ws](https://gitlab.com/cdlr75/aio-kraken-ws) - Python asyncio library for streaming Kraken market data.
- [Aperiodic](https://aperiodic.io/) - Crypto perpetual futures trades, quotes and order-flow metrics via API.
- [Backtesting Arena](https://tradingstrategies.work/api) - Public API for Bitcoin cycle scores and market state indicators.
- [Bitcoinity Data](http://data.bitcoinity.org/) - Bitcoin market and blockchain data with CSV and Excel export.
- [Bitculator](https://bitculator.com/) - Crypto API with cross-exchange prices, sentiment and technical indicators.
- [Bitquery](https://bitquery.io/) - APIs for blockchain and DEX trading data.
- [Codex](https://www.codex.io/) - API for realtime and historical token prices, charts and holders.
- [CoinAPI](https://www.coinapi.io) - Unified crypto market data API across exchanges.
- [CoinBoss](https://www.coinboss.com/) - Crypto API for liquidations, open interest, funding rates and flows.
- [CoinCap API](https://docs.coincap.io/) - API for realtime and historical crypto price data.
- [CoinPaprika](https://coinpaprika.com/api/) - Cryptocurrency price, market and historical OHLCV data API.
- [CoinPaprika Go client](https://github.com/coinpaprika/coinpaprika-api-go-client) - Go client for CoinPaprika crypto price and market data.
- [CoinXview](https://coinxview.com/free-crypto-api) - Crypto price and OHLC data API aggregated across exchanges.
- [Convex Lake](https://convexlake.com) - REST API for crypto derivatives and prediction market data.
- [crypto-crawler-rs](https://github.com/crypto-crawler/crypto-crawler-rs) - Rust crawler for crypto exchange order book and trade messages.
- [CryptoCompare](https://www.cryptocompare.com) - Crypto prices, index and market data API.
- [CryptoCompare API](https://min-api.cryptocompare.com/) - API for crypto market, blockchain and social data.
- [CryptoDataDownload](https://www.cryptodatadownload.com) - Free historical crypto exchange data files.
- [Cryptofeed](https://github.com/bmoscon/cryptofeed) - Python WebSocket feed handler for cryptocurrency exchanges.
- [CryptoHFTData](https://www.cryptohftdata.com) - Historical crypto order books, tick trades and funding rates in Parquet.
- [CryptoInscriber](https://github.com/Optixal/CryptoInscriber) - Downloader for live trade data from crypto exchanges.
- [CryptoMarkets](https://cryptomarkets.cc/developers) - API for crypto exchange listing and delisting announcements.
- [DexPaprika](https://api.dexpaprika.com) - API for DEX pool, token, OHLCV and trade data.
- [DexScreener API](https://docs.dexscreener.com/api/reference) - API for realtime DEX pairs, pools and token profiles.
- [FillBench](https://fillbench.com) - Latency benchmarks for crypto exchange APIs with downloadable datasets.
- [Frostbyte](https://agent-gateway-kappa.vercel.app) - Hosted API gateway for cryptocurrency price data.
- [Hydromancer](https://hydromancer.xyz/hyperliquid-historical-data) - Hyperliquid data API and historical archive of fills and order books.
- [Kaiko](https://www.kaiko.com) - Institutional crypto market data.
- [Laevitas](https://www.laevitas.ch) - Crypto derivatives and options analytics.
- [lake-api](https://github.com/crypto-lake/lake-api) - Python client for Crypto Lake order book and trade data.
- [Microverse Systems](https://microversesystems.com) - WebSocket API for live crypto order books with historical replay.
- [PerpSpread](https://perpspread.com) - Crypto perpetual funding rate arbitrage terminal and data API.
- [tardis-python](https://github.com/tardis-dev/tardis-python) - Python client for Tardis.dev high-frequency crypto market data.
- [Tardis.dev](https://tardis.dev) - Historical tick-level crypto market data.
- [Tessera](https://tesseralytics.dev) - Hyperliquid minute OHLCV data enriched with order flow.

### Data download libraries

- [AData](https://github.com/1nchaos/adata) - Python library for Chinese A-share market data from multiple sources.
- [AKShare](https://github.com/akfamily/akshare) - Python library for Chinese and global financial data.
- [chinesestockapi](https://pypi.org/project/chinesestockapi/) - Python API for getting Chinese stock prices.
- [databento-python](https://github.com/databento/databento-python) - Official Python client for Databento historical and live market data.
- [defeatbeta-api](https://github.com/defeat-beta/defeatbeta-api) - Python market data library offered as Yahoo Finance alternative.
- [EODHD APIs Python Financial Library](https://github.com/EodHistoricalData/EODHD-APIs-Python-Financial-Library) - Python library for EODHD price and fundamentals APIs.
- [fdnpy](https://github.com/financialdatanet/fdnpy) - Python SDK for the FinancialData.Net stock market data API.
- [finagg](https://github.com/theOGognf/finagg) - Python package aggregating free financial API data into SQL databases.
- [finance-go](https://github.com/piquette/finance-go) - Go library for retrieving financial market data.
- [finance-news-aggregator](https://github.com/areed1192/finance-news-aggregator) - Python library collecting financial news from multiple sources.
- [FinanceDataReader](https://github.com/FinanceData/FinanceDataReader) - Python reader for US and Asian stock market data.
- [findatapy](https://github.com/cuemacro/findatapy) - Python library downloading market data from Bloomberg, Yahoo and others.
- [go-quote](https://github.com/markcheno/go-quote) - Go library and CLI for downloading historical price quotes.
- [jqdatasdk](https://github.com/JoinQuant/jqdatasdk) - JoinQuant Python SDK for Chinese financial market data.
- [jugaad-data](https://github.com/jugaad-py/jugaad-data) - Python downloader for Indian NSE, BSE and RBI market data.
- [LSEG Data Library](https://developers.lseg.com/en/api-catalog/lseg-data-platform/lseg-data-library-for-python) - Python library for LSEG Workspace and Data Platform data.
- [market-prices](https://github.com/maread99/market_prices) - Python library building OHLCV datasets aligned to exchange calendars.
- [MarketData.jl](https://github.com/JuliaQuant/MarketData.jl) - Julia package providing financial time series market data.
- [Massive Python client](https://github.com/massive-com/client-python) - Python client for Massive (formerly Polygon.io) market data APIs.
- [Nasdaq Data Link Python client](https://github.com/Nasdaq/data-link-python) - Python client for Nasdaq Data Link datasets.
- [nsetools](https://github.com/vsjha18/nsetools) - Python library for real-time National Stock Exchange of India data.
- [pandas-datareader](https://github.com/pydata/pandas-datareader) - Python remote data access from web sources into pandas DataFrames.
- [pandas-finance](https://github.com/davidastephens/pandas-finance) - Python high-level API for accessing and analysing financial data.
- [pdblp](https://github.com/matthewgilbert/pdblp) - Python interface connecting pandas to the Bloomberg Open API.
- [pwb-toolbox](https://github.com/paperswithbacktest/pwb-toolbox) - Python loader for Papers With Backtest market datasets.
- [pybbg](https://github.com/bpsmith/pybbg) - Python interface to Bloomberg COM APIs.
- [rb3](https://github.com/ropensci/rb3) - R downloaders and parsers for Brazilian B3 exchange data.
- [Rblpapi](https://github.com/Rblp/Rblpapi) - R interface to the Bloomberg API.
- [stock-sdk](https://github.com/chengzuopeng/stock-sdk) - TypeScript SDK with MCP for China, Hong Kong and US stocks.
- [stock_extractor](https://github.com/ZachLiuGIS/stock_extractor) - Python extractors collecting stock data from online sources.
- [tessa](https://github.com/ymyke/tessa) - Python library for asset prices and symbol search.
- [TuShare](https://github.com/waditu/tushare) - Python utility for fetching historical China stock data.
- [twelvedata-python](https://github.com/twelvedata/twelvedata-python) - Official Python client for Twelve Data REST and WebSocket APIs.
- [twmarketdata](https://pypi.org/project/twmarketdata/) - Python client for Taiwan market data with disclosure-date filtering.
- [wallstreet](https://github.com/mcdallas/wallstreet) - Python library for real-time stock and option data.
- [WRDS](https://github.com/wharton/wrds) - Python interface to Wharton Research Data Services.
- [yahooquery](https://github.com/dpguthrie/yahooquery) - Python interface to unofficial Yahoo Finance endpoints.
- [yfinance](https://github.com/ranaroussi/yfinance) - Python library for downloading Yahoo Finance market data.
- [yliveticker](https://github.com/yahoofinancelive/yliveticker) - Python client streaming Yahoo Finance quotes over WebSocket.

### Market data storage & infrastructure

- [ArcticDB](https://github.com/man-group/ArcticDB) - Database for time series and tick data, with Python and C++.
- [CNEquity](https://github.com/rootSunc/CNEquity) - Self-hosted China A-share data lake with DuckDB and MCP access.
- [OrderBooks](https://github.com/tiagosiebler/OrderBooks) - Node.js utilities for maintaining order books from snapshots and deltas.
- [QuestDB](https://github.com/questdb/questdb) - Time-series SQL database used for tick and order book data.

### Calendars & reference data

- [bizdays](https://github.com/wilsonfreitas/python-bizdays) - Python business day calculations with holiday calendars.
- [ccy](https://github.com/quantmind/ccy) - Python module with currency reference data.
- [exchange_calendars](https://github.com/gerrymanoim/exchange_calendars) - Python trading calendars for global stock exchanges.
- [FinanceDatabase](https://github.com/JerBouma/FinanceDatabase) - Database of symbols for equities, ETFs, funds, currencies and crypto.
- [finsymbols](https://github.com/skillachie/finsymbols) - Python retrieval of S&P 500, NYSE, AMEX and NASDAQ symbols.
- [Futures Clock](https://futuresclock.com/en/) - Live open and closed clock and reference for futures markets.
- [pandas_market_calendars](https://github.com/rsheftel/pandas_market_calendars) - Python exchange calendars for pandas trading applications.
- [R-bizdays](https://github.com/wilsonfreitas/R-bizdays) - R business day calculations with holiday calendars.
- [timeDate](https://cran.r-project.org/web/packages/timeDate/index.html) - R date, time and financial center calendar objects.

### Excel & spreadsheet add-ins

- [Bloomberg Excel Add-in](https://www.bloomberg.com/professional/support/software-updates/) - Excel functions for Bloomberg data.
- [Excel Price Feed](https://www.excelpricefeed.com) - Live market data add-in for Excel.
- [MarketXLS](https://marketxls.com) - Stock and options data functions for Excel.
- [PyXLL](https://www.pyxll.com) - Python add-in framework for Excel.
- [QuantLibAddin](https://www.quantlib.org/quantlibaddin/) - Excel support layer for the QuantLib pricing library.
- [xlwings](https://www.xlwings.org) - Python automation and UDFs for Excel.

## Trading Platforms & Broker APIs

Software used to place trades and the APIs behind it.

### Trading platforms

- [Coinigy](https://www.coinigy.com/) - Charting and trading platform connecting multiple crypto exchanges.
- [CQG](https://www.cqg.com) - Professional futures trading and charting platform.
- [cTrader](https://ctrader.com) - Forex and CFD trading platform with cBots.
- [DAS Trader](https://dastrader.com) - Direct-access trading platform for active day traders.
- [Deribit](https://www.deribit.com) - Crypto options and futures trading platform.
- [Fidelity Active Trader Pro](https://www.fidelity.com/trading/advanced-trading-tools/active-trader-pro/overview) - Fidelity desktop platform for active traders.
- [Lightspeed Trader](https://www.lightspeed.com) - Direct-access trading platform for active traders.
- [Medved Trader](https://www.medvedtrader.com) - Multi-broker charting and trading front end.
- [MetaTrader 4](https://www.metatrader4.com) - Forex and CFD trading platform with Expert Advisors.
- [MetaTrader 5](https://www.metatrader5.com) - Multi-asset trading platform with MQL5 automation.
- [Power E*TRADE](https://us.etrade.com/platforms/power-etrade) - Options and futures trading platform from E*TRADE.
- [ProRealTime Trading](https://trading.prorealtime.com) - Charting platform with integrated broker execution.
- [QtBitcoinTrader](https://github.com/JulyIghor/QtBitcoinTrader) - Qt desktop trading client for multiple crypto exchanges.
- [Rithmic R Trader](https://www.rithmic.com) - Futures order routing and market data platform.
- [Sterling Trader](https://www.sterlingtradingtech.com) - Professional order entry and risk platform.
- [tastytrade](https://tastytrade.com) - Options and futures trading platform.
- [thinkorswim](https://www.schwab.com/trading/thinkorswim) - Schwab trading platform with charting, options tools and thinkScript.
- [Trader Workstation](https://www.interactivebrokers.com/en/trading/tws.php) - Interactive Brokers desktop trading platform.
- [TradeStation](https://www.tradestation.com) - Trading platform with EasyLanguage strategy automation.
- [Trading Technologies](https://tradingtechnologies.com) - Professional futures execution platform.
- [Tradovate](https://www.tradovate.com) - Cloud-based futures trading platform.
- [Webull](https://www.webull.com) - Trading app with charts, screeners and paper trading.

### Broker & exchange APIs

- [Alpaca](https://alpaca.markets) - Market data and trading API for quant workflows.
- [Binance API](https://developers.binance.com) - Spot and derivatives trading API for Binance.
- [Bybit API](https://www.bybit.com/) - Crypto spot, derivatives and options trading API.
- [Clear Street API](https://docs.clearstreet.com/) - Broker API for US equities and options trading and data.
- [Coinbase Advanced Trade API](https://docs.cdp.coinbase.com/advanced-trade/docs/welcome) - Trading API for Coinbase.
- [E*TRADE API](https://developer.etrade.com) - Trading and account API for E*TRADE.
- [Femas](http://www.cffexit.com.cn/static/3000201.html) - Trading API and platform for Chinese futures markets.
- [IB API](https://www.interactivebrokers.com.hk/cn/index.php?f=5234&ns=T) - Interactive Brokers API for programmatic trading and account data.
- [IG API](https://labs.ig.com) - Trading API for IG accounts.
- [Interactive Brokers API](https://www.interactivebrokers.com/campus/ibkr-api-page/ibkr-api-home/) - Trading APIs for Interactive Brokers accounts.
- [Korea Investment Open API](https://github.com/koreainvestment/open-trading-api) - Official Korea Investment & Securities trading API samples and MCP tools.
- [Kraken API](https://docs.kraken.com) - Spot and futures trading API for Kraken.
- [Lime Trading API](https://lime.co) - Low-latency equities and options trading API.
- [Robinhood Crypto API](https://docs.robinhood.com) - Crypto trading API from Robinhood.
- [Saxo OpenAPI](https://www.developer.saxo) - Trading API for Saxo Bank accounts.
- [Schwab Trader API](https://developer.schwab.com) - Trading and market data API for Schwab accounts.
- [SnapTrade](https://snaptrade.com) - Unified API for connecting retail brokerage accounts.
- [tastytrade API](https://developer.tastytrade.com) - Trading API for tastytrade accounts.
- [TickerAll](https://tickerall.com) - Hosted API for MetaTrader 4 and 5 trading and data.
- [TradeMux](https://www.trademux.io/) - Trading and market data gateway for MetaTrader and OANDA.
- [TradeStation API](https://api.tradestation.com/docs/) - REST and streaming API for TradeStation accounts.
- [Tradier](https://tradier.com) - Brokerage API for equities and options.
- [Tradovate API](https://api.tradovate.com) - Futures trading API.
- [Zerodha Kite Connect](https://kite.trade) - Trading API for the Indian broker Zerodha.

### Broker API libraries

- [aiomql](https://github.com/Ichinga-Samuel/aiomql) - Asynchronous Python framework for MetaTrader 5 trading bots.
- [alpaca-backtrader-api](https://github.com/alpacahq/alpaca-backtrader-api) - Python integration running Backtrader strategies on Alpaca.
- [alpaca-py](https://github.com/alpacahq/alpaca-py) - Official Python SDK for Alpaca trading and market data APIs.
- [alpaca-trade-api-csharp](https://github.com/alpacahq/alpaca-trade-api-csharp) - C# SDK for the Alpaca trading API.
- [alpaca-trade-api-js](https://github.com/alpacahq/alpaca-trade-api-js) - JavaScript client for the Alpaca trading API.
- [async_rithmic](https://github.com/rundef/async_rithmic) - Python async client for the Rithmic Protocol Buffer API.
- [binance-connector-python](https://github.com/binance/binance-connector-python) - Official Python connector for Binance trading and market data APIs.
- [ccxt](https://github.com/ccxt/ccxt) - Unified crypto exchange trading API for JavaScript, Python and PHP.
- [Coinnect](https://github.com/hugues31/coinnect) - Rust library for cryptocurrency exchange REST APIs.
- [crex](https://github.com/coinrust/crex) - Go trading API library for crypto derivatives exchanges.
- [easytrader](https://github.com/shidenggui/easytrader) - Python library automating stock trading with Chinese brokers.
- [gnzsnz/ib-gateway-docker](https://github.com/gnzsnz/ib-gateway-docker) - Docker image running Interactive Brokers Gateway unattended.
- [goex](https://github.com/nntaoli-project/goex) - Go wrapper for crypto exchange REST and WebSocket APIs.
- [hadrianl/ibapi](https://github.com/hadrianl/ibapi) - Go client for the Interactive Brokers API.
- [ib-tws-api](https://github.com/maxicus/ib-tws-api) - Node.js client for the Interactive Brokers TWS API.
- [IB4m](https://github.com/softwarespartan/IB4m) - MATLAB interface to the Interactive Brokers API.
- [ib_async](https://github.com/ib-api-reloaded/ib_async) - Python library for the Interactive Brokers TWS API.
- [IBrokers](https://cran.r-project.org/web/packages/IBrokers/index.html) - R interface to the Interactive Brokers Trader Workstation API.
- [Jib.jl](https://github.com/lbilli/Jib.jl) - Julia client for the Interactive Brokers API.
- [manhinhang/ib-gateway-docker](https://github.com/manhinhang/ib-gateway-docker) - Small-footprint Docker image for Interactive Brokers Gateway.
- [node-binance-api](https://github.com/jaggedsoft/node-binance-api) - Node.js library for the Binance API.
- [okx-api](https://github.com/tiagosiebler/okx-api) - TypeScript library for OKX REST and WebSocket APIs.
- [OpenAPI.Net](https://github.com/spotware/OpenAPI.Net) - Official .NET library for the cTrader Open API.
- [OpenApiPy](https://github.com/spotware/OpenApiPy) - Official Python SDK for the cTrader Open API.
- [openlimits](https://github.com/nash-io/openlimits) - Rust API client for multiple cryptocurrency exchanges.
- [PENDAX](https://github.com/CompendiumFi/PENDAX-SDK) - JavaScript SDK for crypto exchange trading, data and WebSocket APIs.
- [py-futu-api](https://github.com/FutunnOpen/py-futu-api) - Python SDK for the Futu OpenAPI trading and quote service.
- [pyrh](https://github.com/robinhood-unofficial/pyrh) - Unofficial Python client for the Robinhood API.
- [python-binance](https://github.com/sammchardy/python-binance) - Python wrapper for the Binance exchange API.
- [robin_stocks](https://github.com/jmfernandes/robin_stocks) - Unofficial Python library for trading through Robinhood accounts.
- [rust-ibapi](https://github.com/wboayue/rust-ibapi) - Rust client library for the Interactive Brokers API.
- [schwab-py](https://github.com/alexgolec/schwab-py) - Python client for Schwab accounts, orders and streaming data.
- [Schwabdev](https://github.com/tylerebowers/Schwabdev) - Python wrapper for the Charles Schwab API with streaming quotes.
- [scmhub/ibapi](https://github.com/scmhub/ibapi) - Native Go client for the Interactive Brokers API.
- [Siebly binance](https://github.com/sieblyio/binance) - Node.js and TypeScript SDK for Binance REST and WebSocket APIs.
- [Siebly SDKs](https://siebly.io/sdk) - TypeScript SDKs for crypto exchange REST and WebSocket APIs.
- [stocklook](https://github.com/zbarge/stocklook) - Crypto library for trading bots, market making and account management.
- [tastytrade-api-js](https://github.com/tastytrade/tastytrade-api-js) - Official JavaScript and TypeScript client for the tastytrade API.
- [tastyware/tastytrade](https://github.com/tastyware/tastytrade) - Unofficial async Python SDK for the tastytrade API.
- [UnusualAlpha/ib-gateway-docker](https://github.com/UnusualAlpha/ib-gateway-docker) - Docker image for running headless Interactive Brokers Gateway.
- [XChange](https://github.com/timmolter/XChange) - Java library offering one API across many crypto exchanges.

### Execution, OMS & FIX

- [algobroker](https://github.com/joequant/algobroker) - Python execution engine for algorithmic trading.
- [go-trader](https://github.com/robaho/go-trader) - Go trading exchange simulator with order matching.
- [NexusFix](https://github.com/StratCraftsAI/NexusFix) - C++ FIX protocol engine with zero-copy parsing.
- [OrderMatchingEngine](https://github.com/PIYUSH-KUMAR1809/order-matching-engine) - Lock-free C++ order matching engine.
- [PyLOB](https://github.com/DrAshBooth/PyLOB) - Limit order book written in Python.
- [QuickFIX](https://github.com/quickfix/quickfix) - C++ engine implementing the FIX protocol.
- [QuickFIX/Go](https://github.com/quickfixgo/quickfix) - Go implementation of the FIX protocol.
- [QuickFIX/J](https://github.com/quickfix-j/quickfixj) - Java engine implementing the FIX protocol.
- [QuickFIX/n](https://github.com/connamara/quickfixn) - FIX protocol engine for .NET written in C#.

## Backtesting & Strategy Building

Test strategies on historical data, with or without code.

### No-code backtesting

- [Algorier](https://algorier.com) - Natural-language trading strategy builder with backtesting and forward testing.
- [Build Alpha](https://www.buildalpha.com) - No-code strategy building and validation.
- [CoinTester](https://cointester.io) - No-code crypto strategy builder with historical backtesting.
- [Composer](https://www.composer.trade) - No-code builder for automated investing strategies.
- [Crypto DCA Calculator](https://cryptodcacalc.com/) - Backtests dollar-cost averaging against lump-sum crypto purchases.
- [Forex Tester](https://forextester.com) - Forex backtesting and manual trade simulation.
- [Guorn](https://guorn.com/) - Chinese web platform for stock screening and backtesting without code.
- [Option Omega](https://optionomega.com/) - Options strategy backtesting and automation.
- [Portfolio123](https://www.portfolio123.com/) - Rules-based stock strategy research platform.
- [RealTest](https://mhptrading.com) - Fast portfolio backtesting with a script language.
- [Testfol.io](https://testfol.io/) - Portfolio backtesting across global markets.
- [Tradewell](https://tradewell.app) - No-code backtesting from plain-language rules.
- [Trading Blox](https://www.tradingblox.com) - Portfolio-level system testing for futures traders.
- [Wealth-Lab](https://www.wealth-lab.com) - Strategy building and backtesting with drag-and-drop blocks.

### Hosted backtesting platforms

- [AmiBroker](https://www.amibroker.com) - AFL-based portfolio backtesting and market analysis.
- [BigQuant](https://bigquant.com) - Machine learning platform for quantitative investment research.
- [Blueshift](https://blueshift.quantinsti.com) - Hosted Python backtesting and live trading.
- [JoinQuant](https://www.joinquant.com/) - Hosted Python platform for quantitative research and backtesting in China.
- [Numerai](https://numer.ai) - Data science tournament that feeds a hedge fund.
- [QuantConnect](https://www.quantconnect.com) - Open-source multi-asset algorithm research platform.
- [Quantiacs](https://quantiacs.com) - Strategy development platform with funded contests.
- [Uqer](https://uqer.datayes.com/) - DataYes hosted Python platform for quantitative research and backtesting.
- [WorldQuant BRAIN](https://platform.worldquantbrain.com) - Web platform for simulating alpha expressions.

### Backtesting frameworks

- [0xArchive Backtest](https://github.com/0xArchiveIO/0xarchive-quant) - Rust backtest engine for Python strategies on Hyperliquid perpetuals.
- [abu](https://github.com/bbfamily/abu) - Python quant trading system for stocks, futures, options and crypto.
- [AlphaForge](https://alforgelabs.com) - Proprietary local command-line tool for strategy backtesting and optimization.
- [backtester-mcp](https://pypi.org/project/backtester-mcp/) - Local backtesting engine with overfitting checks and MCP server.
- [backtesting.py](https://github.com/kernc/backtesting.py) - Python framework for backtesting trading strategies on historical data.
- [Backtrader](https://www.backtrader.com) - Python framework with 122+ trading indicators.
- [Barter](https://github.com/barter-rs/barter-rs) - Rust framework for event-driven backtesting and live trading.
- [basana](https://github.com/gbeced/basana) - Python async event-driven trading framework focused on crypto.
- [Better Quant](https://github.com/byrnexu/betterquant) - C++ framework for live quantitative trading.
- [Blankly](https://github.com/Blankly-Finance/Blankly) - Python framework for backtesting, paper trading and live deployment.
- [Blave Agent](https://github.com/Blave-TW/blave-agent) - macOS workspace where coding agents write and backtest trading strategies.
- [blotter](https://github.com/braverock/blotter) - R transaction and portfolio accounting infrastructure for trading simulation.
- [Botvana](https://github.com/featherenvy/botvana) - Event-driven trading system written in Rust.
- [bt](https://github.com/pmorissette/bt) - Python backtesting library built around composable strategy trees.
- [crypto-trading-strategy-backtester](https://github.com/Erfaniaa/crypto-trading-strategy-backtester) - Simulator and backtester for cryptocurrency trading strategies.
- [fast-trade](https://github.com/jrmeier/fast-trade) - Python backtesting library built on pandas with portable strategy definitions.
- [fastquant](https://github.com/enzoampil/fastquant) - Python library for backtesting investment strategies with little code.
- [FinHack](https://github.com/FinHackCN/finhack) - Python quant framework covering data, factors, backtesting and live trading.
- [finlab](https://pypi.org/project/finlab/) - Python package for Taiwan stock data, factor research and backtesting.
- [finmarketpy](https://github.com/cuemacro/finmarketpy) - Python library for backtesting trading strategies and analysing markets.
- [FlashFunk](https://github.com/HFQR/FlashFunk) - Rust runtime for high-performance trading strategies.
- [goex_backtest](https://github.com/nntaoli-project/goex_backtest) - Go order book backtester built around goex.
- [Gunbot Quant](https://github.com/GuntharDeNiro/gunbot-quant) - Python market screener and multi-asset backtesting toolkit.
- [hftbacktest](https://github.com/nkaz001/hftbacktest) - High-frequency backtester modelling queue position and latency from tick data.
- [Hikyuu](https://github.com/fasiondog/hikyuu) - C++ and Python quantitative framework for analysis and backtesting.
- [Investing Algorithm Framework](https://github.com/coding-kitties/investing-algorithm-framework) - Python framework for developing, backtesting and deploying trading bots.
- [Kaspar-HFT](https://github.com/vincent212/kaspar-hft) - C++ trading system with queue-exact order book simulation and live trading.
- [Lean](https://github.com/QuantConnect/Lean) - QuantConnect's open-source algorithmic trading engine for C# and Python.
- [Lumibot](https://github.com/Lumiwealth/lumibot) - Python framework sharing strategy code between backtesting and live trading.
- [Manifold-BT](https://github.com/manifoldbt/manifoldbt) - Rust backtesting engine for Python with walk-forward and Monte Carlo.
- [Moonshot](https://github.com/quantrocket-llc/moonshot) - Pandas-based vectorized backtester and trading engine for QuantRocket.
- [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) - Rust and Python event-driven backtester and live trading platform.
- [NowTrade](https://github.com/edouardpoitras/NowTrade) - Python library for backtesting mechanical stock and currency strategies.
- [PineForge](https://github.com/pineforge-4pass/pineforge-engine) - C++ offline backtest engine for transpiled PineScript v6 strategies.
- [pinkfish](https://github.com/fja05680/pinkfish) - Python backtester and spreadsheet library for security analysis.
- [pyalgotrade-cn](https://github.com/Yam-cn/pyalgotrade-cn) - PyAlgoTrade fork adding China A-share backtesting and Tushare quotes.
- [PyBroker](https://github.com/edtechre/pybroker) - Python algorithmic trading with machine learning and walkforward analysis.
- [pyqstrat](https://github.com/abbass2/pyqstrat) - Python library for transparent backtesting of quantitative strategies.
- [pysystemtrade](https://github.com/robcarver17/pysystemtrade) - Python systematic futures trading system by Rob Carver.
- [QF-Lib](https://github.com/quarkfin/qf-lib) - Python event-driven backtester with portfolio tools and broker integrations.
- [QSTrader](https://github.com/mhallsmoore/qstrader) - Python event-driven backtesting simulation engine for systematic strategies.
- [QTradeX Algo Trading SDK](https://github.com/squidKid-deluxe/QTradeX-Algo-Trading-SDK) - Python framework for designing, backtesting and deploying crypto bots.
- [QUANTAXIS](https://github.com/yutiansut/quantaxis) - Quantitative framework for data, backtesting and trading, focused on China.
- [quantdigger](https://github.com/QuantFans/quantdigger) - Python quantitative backtesting framework with concise strategy syntax.
- [Quantdom](https://github.com/constverum/Quantdom) - Python backtesting framework with a desktop graphical interface.
- [QuantFabric](https://github.com/QuantFabric/QuantFabric) - C++ trading system for Chinese futures, stock and bond markets.
- [quantitative](https://github.com/jeffrey-liang/quantitative) - Python library for quantitative finance and backtesting.
- [QuantJourney Backtester](https://github.com/QuantJourneyOrg/quantjourney-bt) - Python backtesting engine with order simulation and walk-forward validation.
- [quantstrat](https://github.com/braverock/quantstrat) - R framework for building and backtesting signal-based trading systems.
- [quanttrader](https://github.com/letianzj/quanttrader) - Event-driven Python library for backtesting and live trading.
- [RQAlpha](https://github.com/ricequant/rqalpha) - Extensible Python backtesting and trading framework for multiple securities.
- [rust_bt](https://github.com/jensnesten/rust_bt) - Low-latency backtesting engine written in Rust.
- [StarQuant](https://github.com/physercoe/starquant) - Python and C++ system for quantitative trading and backtesting.
- [StockSharp](https://github.com/StockSharp/StockSharp) - C# platform for building trading robots across multiple markets.
- [Strategems.jl](https://github.com/JTAmos/Strategems.jl) - Julia library for developing and backtesting systematic strategies.
- [TqSdk](https://github.com/shinnytech/tqsdk-python) - Python SDK for futures and options data, backtesting and live trading.
- [TradeFrame](https://github.com/rburkholder/trade-frame) - C++ framework for testing options automated trading with Interactive Brokers.
- [TradeSight](https://github.com/rmbell09-lang/tradesight) - Self-hosted AI strategy backtesting and paper trading via Alpaca.
- [Trading Strategy](https://github.com/tradingstrategy-ai/getting-started) - Python framework for backtesting and live trading on decentralised exchanges.
- [vectorbt](https://github.com/polakowo/vectorbt) - Python vectorized backtesting and research library built on NumPy.
- [VeighNa (vnpy)](https://github.com/vnpy/vnpy) - Python framework for building quantitative trading systems.
- [WonderTrader](https://github.com/wondertrader/wondertrader) - C++ and Python framework for quant research and live trading.
- [zipline-reloaded](https://github.com/stefan-jansen/zipline-reloaded) - Community-maintained Python fork of the Zipline event-driven backtester.
- [zvt](https://github.com/zvtvz/zvt) - Python framework for market data, factors, stock selection and backtesting.

### Market replay & simulators

- [AltcoinFantasy](https://www.altcoinfantasy.com/) - Crypto trading simulator with virtual portfolio contests.
- [CryptoParrot](https://cryptoparrot.com/) - Cryptocurrency paper trading simulator.
- [DeepMarket](https://github.com/LeonardoBerti00/DeepMarket) - Limit order book simulation using a Transformer diffusion model.
- [FX Replay](https://www.fxreplay.com) - Historical market replay and trade review.
- [LFEST](https://github.com/MathisWellmann/lfest-rs) - Rust simulated perpetual futures exchange for testing strategies.
- [ThinkOnDemand](https://toslc.thinkorswim.com/center/howToTos/thinkManual/OnDemand) - Historical market replay inside thinkorswim.
- [Trader Sim](https://tradersim.com) - Day trading replay simulator.
- [TraderHarness](https://github.com/HephaestLab/TraderHarness) - Backtesting environment for LLM trading agents on China A-shares.
- [TradingGym](https://github.com/Yvictor/TradingGym) - Trading environment for reinforcement learning agents and rule-based strategies.

### Research environments

- [AlphaPy](https://github.com/ScottfreeLLC/AlphaPy) - Python AutoML framework for market speculation and prediction models.
- [aurumq-rl](https://github.com/yupoet/aurumq-rl) - Reinforcement learning stock selection framework for China A-shares.
- [AutoHypothesis](https://github.com/arteemg/AutoHypothesis) - Agentic Python framework for hypothesis-driven alpha research and validation.
- [bulbea](https://github.com/achillesrasquinha/bulbea) - Python deep learning library for stock prediction and modelling.
- [Fincept Terminal](https://github.com/Fincept-Corporation/FinceptTerminal) - Finance terminal for market analytics, investment research and economic data.
- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) - Python deep reinforcement learning library for automated trading.
- [mlfinlab](https://github.com/hudson-and-thames/mlfinlab) - Python implementations of financial machine learning techniques by Lopez de Prado.
- [OpenBB](https://github.com/OpenBB-finance/OpenBB) - Open-source investment research platform and Python SDK.
- [Orallexa](https://github.com/alex-jb/orallexa-ai-trading-agent) - Python AI trading system combining machine learning models with LLM synthesis.
- [PRISM-INSIGHT](https://github.com/dragon1086/prism-insight) - Multi-agent stock analysis and automated trading for Korean and US markets.
- [Prismind](https://github.com/FelixZhang028/Prismind) - Open-source China A-share research, screening and backtesting workbench.
- [Qlib](https://github.com/microsoft/qlib) - Microsoft's Python platform for AI-based quantitative investment research.
- [tradingview-mcp](https://github.com/atilaahmettaner/tradingview-mcp) - MCP server giving AI assistants screeners, technical analysis and backtests.
- [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) - Python multi-agent finance research agent with natural language input and backtesting.

## Automation & Trading Bots

Turn rules and alerts into orders.

### Algo trading platforms

- [Auto-Trader](http://www.atrader.com.cn/portal.php) - MATLAB-based quantitative trading platform.
- [Collective2](https://collective2.com) - Strategy marketplace with broker auto-trading.
- [MultiCharts China](https://www.multicharts.cn/) - Chinese edition of the MultiCharts automated trading software.
- [Option Alpha](https://optionalpha.com) - Options strategy automation and backtesting.
- [QuantRocket](https://www.quantrocket.com) - Python quant research and trading platform.
- [QuantVue](https://www.quantvue.io) - Automated futures trading strategies.
- [Surmount](https://surmount.ai) - Automated investing strategy marketplace.
- [Tickeron](https://tickeron.com) - AI pattern recognition and trading robots.
- [TradersPost](https://traderspost.io) - Automates TradingView and TrendSpider alerts to brokers.

### Alert-to-order & trade copiers

- [Alertatron](https://alertatron.com) - Routes TradingView alerts to crypto exchanges.
- [AutoView](https://autoview.com) - Browser extension that executes TradingView alerts.
- [Duplikium](https://www.trade-copier.com) - Cloud trade copier across brokers.
- [Nyria](https://nyria.io/) - Service routing TradingView, Discord and Telegram alerts into broker orders.
- [PickMyTrade](https://pickmytrade.trade) - TradingView alert automation for futures brokers.
- [SignalStack](https://signalstack.com) - Converts alerts from charting tools into broker orders.
- [Tradesyncer](https://tradesyncer.com) - Futures trade copier across accounts.
- [TV-Hub](https://www.tv-hub.org/) - Hosted execution of TradingView alerts on crypto exchanges.
- [WunderTrading](https://wundertrading.com) - Crypto bots and TradingView alert automation.

### Crypto trading bot platforms

- [3Commas](https://3commas.io) - Crypto trading bots and smart order terminal.
- [Bitsgap](https://bitsgap.com) - Crypto grid and DCA bots across exchanges.
- [Coinrule](https://coinrule.com) - Rule-based crypto trading automation.
- [Cryptohopper](https://www.cryptohopper.com) - Hosted crypto trading bot with a strategy marketplace.
- [Darkbot](https://darkbot.io/) - Cloud crypto bot with grid, DCA and custom strategies.
- [Gunbot](https://www.gunbot.com) - Self-hosted crypto trading bot.
- [HaasOnline](https://www.haasonline.com) - Scriptable crypto trading bot platform.
- [Kryll](https://www.kryll.io) - Visual crypto strategy builder.
- [Pionex](https://www.pionex.com) - Crypto exchange with built-in grid and DCA bots.
- [TradeSanta](https://tradesanta.com) - Cloud crypto trading bots.

### Open-source trading bots

- [Binance Triangle Arbitrage](https://github.com/bmino/binance-triangle-arbitrage) - Bot that detects triangular arbitrage opportunities on Binance.
- [binance-futures-trading-bot](https://github.com/Erfaniaa/binance-futures-trading-bot) - Multi-strategy trading bot for Binance Futures with Telegram integration.
- [bitcoin-arbitrage](https://github.com/maxme/bitcoin-arbitrage) - Python detector for Bitcoin arbitrage opportunities across exchanges.
- [Bowhead](https://github.com/joeldg/bowhead) - PHP crypto trading bot framework with REST API and console.
- [BVA](https://github.com/bitcoinvsalts/node-binance-trader) - Binance trading strategy and portfolio management framework for Node.js.
- [BX-bot](https://github.com/gazbert/bxbot) - Java Bitcoin trading bot.
- [c-binance-future-quant](https://github.com/Melelery/c-binance-future-quant/tree/main) - Python system architecture for Binance futures quant trading.
- [Cassandre](https://github.com/cassandre-tech/cassandre-trading-bot) - Java and Spring framework for building crypto trading bots.
- [coinbase-market-making-bot](https://github.com/algotrading-lab/coinbase-market-making-bot) - TypeScript market-making bot for Coinbase.
- [crypto-trading-bot](https://github.com/Haehnchen/crypto-trading-bot) - Node.js crypto trading bot for exchanges including Binance and Bitfinex.
- [DEXBot](https://github.com/Codaone/DEXBot) - Trading bot offering market-making strategies for decentralized exchange markets.
- [freqtrade](https://github.com/freqtrade/freqtrade) - Python crypto trading bot with backtesting and Telegram control.
- [FreqUI](https://github.com/freqtrade/frequi) - Vue web interface for monitoring and controlling freqtrade bots.
- [futu_algo](https://github.com/billpwchan/futu_algo) - Hong Kong stock algo trading system built on Futu OpenAPI.
- [GoCryptoTrader](https://github.com/thrasher-corp/gocryptotrader) - Go crypto trading bot and framework for multiple exchanges.
- [godzilla.dev](https://godzilla.dev) - C++ and Python framework for crypto market making and arbitrage.
- [Hummingbot](https://github.com/CoinAlpha/hummingbot) - Python framework for crypto market making bots.
- [Hummingbot Dashboard](https://github.com/hummingbot/dashboard) - Web dashboard for configuring and monitoring Hummingbot strategies.
- [hummingbot-api](https://github.com/hummingbot/hummingbot-api) - API server for managing multiple Hummingbot bot instances.
- [Intelligent Trading Bot](https://github.com/asavinov/intelligent-trading-bot) - Python bot generating trade signals with machine learning and feature engineering.
- [Jesse](https://github.com/jesse-ai/jesse) - Python framework for researching, backtesting and trading crypto strategies.
- [Jiji](https://github.com/unageanu/jiji2) - Ruby forex algorithmic trading framework using the OANDA API.
- [K](https://github.com/ctubio/Krypto-trading-bot) - Self-hosted low-latency crypto market making bot with web interface.
- [magic8bot](https://github.com/magic8bot/magic8bot) - Cryptocurrency trading bot built with Node.js and MongoDB.
- [MyCryptoBot](https://github.com/diogomatoschaves/MyCryptoBot) - Open-source crypto trading and backtesting platform.
- [OctoBot](https://github.com/Drakkar-Software/OctoBot) - Open-source crypto bot with technical analysis, arbitrage and web interface.
- [OpenTrader](https://github.com/bludnic/opentrader) - Self-hosted crypto bot with GRID and DCA strategies and UI.
- [PandoraTrader](https://github.com/pegasusTrader/PandoraTrader) - C++ high-frequency trading framework for the Chinese CTP interface.
- [Prop](https://github.com/fremantle-industries/prop) - Elixir trading platform for strategy research, execution and operation.
- [pyktrader](https://github.com/harvey1673/pyktrader) - Python trading platform using the CTP interface and vn.py event engine.
- [PyTrendFollow](https://github.com/chrism2671/PyTrendFollow) - Python system for trend following futures trading.
- [QuantDinger](https://github.com/OpenByteInc/QuantDinger) - Self-hosted platform for Python strategy backtesting and live trading.
- [Solie](https://github.com/cunarist/solie) - Trading bot for Binance futures with custom strategies and simulation.
- [StrateQueue](https://github.com/StrateQueue/StrateQueue) - Python library deploying backtested strategies to live or paper brokers.
- [Superalgos](https://github.com/Superalgos/Superalgos) - Visual design, backtesting and deployment of crypto trading bots.
- [Tai](https://github.com/fremantle-industries/tai) - Elixir toolkit for real-time market data and trade execution.
- [the0](https://github.com/alexanderwanyoike/the0) - Self-hosted execution engine running trading bots in isolated containers.
- [ThetaGang](https://github.com/brndnmtthws/thetagang) - Interactive Brokers bot that runs the options wheel strategy.
- [TRA](https://github.com/BijectiveLabs/bitra) - Python system where language models propose trades and deterministic rules decide.
- [triangular-arbitrage2](https://github.com/zlq4863947/triangular-arbitrage2) - TypeScript server application for crypto triangular arbitrage.
- [Tribeca](https://github.com/michaelgrosner/tribeca) - Node.js high-frequency market-making platform for cryptocurrencies.
- [WolfBot](https://github.com/Ekliptor/WolfBot) - TypeScript crypto trading bot for Node.js.
- [wolfinch](https://github.com/ldmonko/wolfinch) - Modular Python trading bot for equity and crypto markets.
- [Workbench](https://github.com/fremantle-industries/workbench) - Elixir application for managing distributed trading operations.

## Options & Derivatives

Options analytics, pricing and positioning.

### Options analytics

- [Cboe LiveVol](https://www.livevol.com/) - Live options-flow and earnings analytics.
- [ConvexValue](https://convexvalue.com/) - Live options flow and dealer hedging analytics.
- [IVolatility](https://www.ivolatility.com/) - Options backtesting and market data.
- [OptionCharts](https://optioncharts.io) - Options charts, activity scans, and paper trading.
- [Optionistics](https://www.optionistics.com) - Options calculators, probability and price history.
- [OptionNet Explorer](https://www.optionnetexplorer.com) - Options analysis and backtesting software.
- [Options AI](https://www.optionsai.com) - Expected-move charts and visual options trades.
- [ORATS](https://orats.com) - Options data, volatility signals and strategy testing.
- [Predicting Alpha](https://www.predictingalpha.com) - Volatility data and tools for options sellers.
- [TradingBlock](https://www.tradingblock.com) - Options trading platform with risk analysis.

### Options strategy builders

- [CBOE Options Calculator](https://www.cboe.com/education/tools/options-calculator/) - Options price and Greeks calculator.
- [eDeltaPro](https://www.edeltapro.com) - Options backtesting and position analysis.
- [OIC Options Calculator](https://www.optionseducation.org/toolsoptionquotes/optionscalculator) - Options pricing and probability calculators.
- [Opstra](https://opstra.definedge.com) - Options strategy builder for Indian markets.
- [opstrat](https://github.com/hashABCD/opstrat) - Python library for plotting payoff diagrams of multi-leg options.
- [Option Workbench](https://www.optionstrategist.com) - Options analysis tools from McMillan.
- [optionlab](https://github.com/rgaveiga/optionlab) - Python library for evaluating option trading strategies.
- [Options Profit Calculator](https://www.optionsprofitcalculator.com) - Options strategy calculator with time-based returns.
- [OptionsPlay](https://www.optionsplay.com/) - Options strategy building with income screeners.
- [OptionStrat](https://optionstrat.com) - Options strategy builder and flow analysis.
- [OptionSuite](https://github.com/sirnfs/OptionSuite) - Python framework for backtesting and live trading options strategies.
- [optopsy](https://github.com/goldspanlabs/optopsy) - Python library for backtesting multi-leg options strategies.
- [Quantcha](https://www.quantcha.com/) - Options search and strategy backtesting platform for US options.
- [Sensibull](https://sensibull.com) - Options strategy platform for Indian markets.

### Dealer positioning & GEX

- [FirmTape](https://firmtape.com) - SPX dealer positioning analytics with a historical session archive.
- [FlashAlpha](https://flashalpha.com) - Options analytics API for gamma exposure, greeks and volatility.
- [Gamma Edge](https://www.gammaedge.us) - Gamma exposure levels for index traders.
- [gammagrid](https://github.com/gammagrid/gammagrid) - Self-hosted dashboard for gamma exposure and dealer positioning.
- [GammaPlot](https://gammaplot.com/) - Hosted gamma exposure charts for SPY, QQQ and SPX.
- [gex-tracker](https://github.com/Matteo-Ferrara/gex-tracker) - Python tool calculating and charting options gamma exposure.
- [GEXBot](https://www.gexbot.com) - Real-time gamma exposure data.
- [MenthorQ](https://menthorq.com) - Futures options gamma and market analytics.
- [SpotGamma](https://spotgamma.com) - Options positioning and stock-market levels.
- [SPX-Gamma-Exposure](https://github.com/jensolson/SPX-Gamma-Exposure) - Python calculation of gamma exposure for S&P 500 index options.
- [SqueezeMetrics](https://squeezemetrics.com) - Daily DIX and GEX historical research.
- [Tier1 Alpha](https://www.tier1alpha.com) - Market structure and dealer positioning research.
- [Vol.land](https://vol.land) - Dealer positioning and volatility dashboards.

### Volatility analytics

- [Cboe VIX Dashboard](https://www.cboe.com/tradable_products/vix/) - Official VIX index data and term structure.
- [crypto-volatility-surface](https://github.com/joshuapjacob/crypto-volatility-surface) - Python dashboard for Binance crypto implied volatility surfaces.
- [Derbit-Volatility-Visulization](https://github.com/pengjin2/Derbit-Volatility-Visulization) - Python visualization of implied volatility for Deribit crypto options.
- [py_lets_be_rational](https://github.com/vollib/py_lets_be_rational) - Python implementation of Jaeckel's implied volatility inversion method.
- [pysabr](https://github.com/ynouri/pysabr) - Python implementation of the SABR volatility smile model.
- [RND](https://cran.r-project.org/web/packages/RND/index.html) - R extraction of risk-neutral densities from option prices.
- [StochVolModels](https://github.com/ArturSepp/StochVolModels) - Python pricing and simulation for Heston and log-normal stochastic volatility models.
- [vol-surface-visualizer](https://github.com/dwasse/vol-surface-visualizer) - Python plotting of crypto options implied volatility surfaces.
- [Volatility Lab](https://vlab.stern.nyu.edu) - NYU volatility and risk model estimates.
- [volatility-trading](https://github.com/jasonstrimpel/volatility-trading) - Python volatility estimators based on Euan Sinclair's work.

### Derivatives pricing libraries

- [AbsBox](https://github.com/yellowbean/AbsBox) - Python cashflow modelling for asset-backed and mortgage-backed securities.
- [AmericanCallOpt](https://cran.r-project.org/web/packages/AmericanCallOpt/index.html) - R pricing for American call options on payout-generating assets.
- [CustomDerivative](https://cran.r-project.org/package=CustomDerivative) - R Monte Carlo pricing and Greeks for custom derivative payoffs.
- [derivmkts](https://cran.r-project.org/web/packages/derivmkts/index.html) - R functions for derivatives pricing, companion to Derivatives Markets.
- [fAsianOptions](https://cran.r-project.org/web/packages/fAsianOptions/index.html) - R package for valuing Asian options.
- [fBonds](https://cran.r-project.org/web/packages/fBonds/index.html) - R package for bond pricing and interest rate models.
- [fExoticOptions](https://cran.r-project.org/web/packages/fExoticOptions/index.html) - R package for valuing exotic options.
- [FinancePy](https://github.com/domokane/FinancePy) - Python library for pricing and risk management of financial derivatives.
- [finmath.net](https://www.finmath.net/) - Java library of mathematical finance algorithms and methods.
- [finmc](https://pypi.org/project/finmc/) - Python Monte Carlo framework for pricing financial derivatives.
- [finoptions](https://github.com/bbcho/finoptions-dev) - Python port of the R fOptions option pricing package.
- [fOptions](https://cran.r-project.org/web/packages/fOptions/index.html) - R package for pricing and evaluating basic options.
- [fypy](https://github.com/jkirkby3/fypy) - Python library for pricing vanilla and exotic options.
- [JQuantLib](https://github.com/frgomes/jquantlib) - Java port of the QuantLib quantitative finance framework.
- [LSMonteCarlo](https://cran.r-project.org/web/packages/LSMonteCarlo/index.html) - R American option pricing with least squares Monte Carlo.
- [MibianLib](https://github.com/yassinemaaroufi/MibianLib) - Python library for Black-Scholes and Merton option pricing with Greeks.
- [Miletus.jl](https://github.com/JuliaComputing/Miletus.jl) - Julia language for defining and valuing financial contracts.
- [OptHedging](https://cran.r-project.org/web/packages/OptHedging/index.html) - R estimation of option values and hedging strategies.
- [OptionPricing](https://cran.r-project.org/web/packages/OptionPricing/index.html) - R option pricing with efficient simulation algorithms.
- [optlib](https://github.com/dbrojas/optlib) - Python library for pricing financial options.
- [PROJ Option Pricing](https://github.com/jkirkby3/PROJ_Option_Pricing_Matlab) - Matlab library for pricing vanilla and exotic options.
- [py_vollib](https://github.com/vollib/py_vollib) - Python implementation of Black-Scholes pricing, implied volatility and Greeks.
- [py_vollib_vectorized](https://github.com/marcdemers/py_vollib_vectorized) - Vectorized Python implied volatility and Greeks for whole option chains.
- [PyQL](https://github.com/enthought/pyql) - Python wrapper around the QuantLib pricing library.
- [Q-Fin](https://github.com/RomanMichaelPaolucci/Q-Fin) - Python library for mathematical finance and option pricing.
- [QLNet](https://github.com/amaggiulli/qlnet) - C# port of the QuantLib derivatives pricing library.
- [quantfin](https://github.com/boundedvariation/quantfin) - Quantitative finance library written in pure Haskell.
- [QuantLib](https://github.com/lballabio/QuantLib) - C++ library for derivatives pricing and quantitative finance.
- [QuantLib-Python](https://pypi.org/project/QuantLib/) - Python bindings for the QuantLib pricing and term structure library.
- [QuantLib-SWIG](https://github.com/lballabio/QuantLib-SWIG) - Bindings exposing the QuantLib pricing library to other languages.
- [QuantLib.jl](https://github.com/pazzo83/QuantLib.jl) - Julia implementation of the QuantLib library.
- [QuantMath](https://github.com/MarcusRainbow/QuantMath) - Rust library for risk-neutral pricing and risk.
- [Quantsbin](https://github.com/quantsbin/Quantsbin) - Python tools for pricing and plotting vanilla options and Greeks.
- [R-fixedincome](https://github.com/wilsonfreitas/R-fixedincome) - R tools for fixed income calculations.
- [rateslib](https://github.com/attack68/rateslib) - Python library for pricing bonds, futures, swaps and FX derivatives.
- [RQuantLib](https://github.com/eddelbuettel/rquantlib) - R interface to the QuantLib pricing library.
- [SmithWilsonYieldCurve](https://cran.r-project.org/web/packages/SmithWilsonYieldCurve/index.html) - R yield curve construction using the Smith-Wilson method.
- [stochastic-rs](https://stochastic.rust-dd.com) - Rust stochastic process simulation, option pricing and volatility surfaces.
- [Strata](https://strata.opengamma.io/) - Java library for derivatives analytics and market risk from OpenGamma.
- [tf-quant-finance](https://github.com/google/tf-quant-finance) - TensorFlow library for quantitative finance from Google.
- [torchquant](https://github.com/jialuechen/torchquant) - PyTorch-based option pricing and Greeks using automatic differentiation.
- [VarSwapPrice](https://cran.r-project.org/web/packages/VarSwapPrice/index.html) - R package for pricing variance swaps on equity indices.
- [vollib](https://github.com/vollib/vollib) - Python library for option prices, implied volatility and Greeks.
- [willowtree](https://github.com/federicomariamassari/willowtree) - Python willow tree lattice for pricing derivatives.
- [ycinterextra](https://cran.r-project.org/web/packages/ycinterextra/index.html) - R yield curve interpolation and extrapolation.
- [YieldCurve](https://cran.r-project.org/web/packages/YieldCurve/index.html) - R package for modelling and estimating yield curves.

### Futures & commodities

- [CFTC Commitments of Traders](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) - Weekly futures positioning reports.
- [China Exchange Circulars](https://chinaexchangecirculars.com/zh/) - Chinese futures exchange notices and trading parameters with RSS and JSON.
- [CME Group Tools](https://www.cmegroup.com/tools-information.html) - Exchange calculators and market data tools.
- [Moore Research Center](https://www.mrci.com) - Seasonal futures and spread research.
- [SpreadCharts](https://spreadcharts.com) - Futures spread, seasonality and COT charts.
- [Tradingster](https://www.tradingster.com) - Free COT report charts.

## Portfolio & Risk

Track holdings, measure performance, optimise and manage risk.

### Portfolio trackers

- [alphai-tui](https://github.com/makeev/alphai-tui) - Rust terminal dashboard for stock quotes, charts and portfolio tracking.
- [Delta](https://delta.app) - Multi-asset investment tracker app.
- [Dividend.watch](https://dividend.watch) - Dividend portfolio tracker.
- [DivTracker](https://divtracker.app) - Dividend tracking app.
- [Empower](https://www.empower.com) - Net worth and investment tracking dashboard.
- [getquin](https://www.getquin.com) - Portfolio tracker and investor community.
- [Ghostfolio](https://ghostfol.io) - Open-source wealth management and portfolio tracker.
- [Kubera](https://www.kubera.com) - Net worth tracker across banks, brokers and crypto.
- [Parqet](https://parqet.com) - Portfolio tracker for European investors.
- [Portfin](https://portfin.app) - Mobile portfolio tracker for stocks, ETFs and crypto.
- [Portfolio Performance](https://www.portfolio-performance.info) - Open-source desktop portfolio tracker.
- [Portseido](https://www.portseido.com) - Portfolio performance tracker with benchmarks.
- [Sharesight](https://www.sharesight.com) - Global investment portfolio and dividend tracking.
- [Simply Safe Dividends](https://www.simplysafedividends.com/) - Dividend safety scoring and portfolio tracking.
- [Snowball Analytics](https://snowball-analytics.com) - Dividend and portfolio tracker.
- [Stock Events](https://stockevents.app) - Portfolio tracker with dividend and earnings calendar.
- [Track Your Dividends](https://trackyourdividends.com) - Dividend income tracker.
- [UpdraftFi](https://www.updraftfi.com/) - Net worth tracker covering crypto, DeFi, stocks, cash and property.
- [Wealthfolio](https://wealthfolio.app) - Open-source local-first investment tracker.
- [Wealthica](https://wealthica.com) - Investment aggregation dashboard for Canadians.
- [Yahoo Finance Portfolios](https://finance.yahoo.com/portfolios/) - Free holdings and watchlist tracker.

### Portfolio analysis & rebalancing

- [backtest](https://cran.r-project.org/web/packages/backtest/index.html) - R package for portfolio-based tests of conjectures about instruments.
- [Backtest by Curvo](https://curvo.eu/backtest/) - Portfolio backtesting for European index investors.
- [EigenLedger](https://github.com/santoshlite/EigenLedger) - Python library for portfolio backtesting, optimization and risk analysis.
- [Empyrial](https://github.com/ssantoshp/Empyrial) - Python library for portfolio analysis and investment reporting.
- [fund-strategy](https://github.com/SunshowerC/fund-strategy) - TypeScript tool for backtesting and analyzing fund investment strategies.
- [Kwanti](https://www.kwanti.com) - Portfolio analytics for financial advisers.
- [Lazy Portfolio ETF](https://www.lazyportfolioetf.com) - Returns and statistics for model portfolios.
- [M1 Finance](https://m1.com) - Pie-based investing with automatic rebalancing.
- [Optuma](https://www.optuma.com) - Portfolio rebalancing and market research.
- [Passiv](https://passiv.com) - Portfolio rebalancing tool for brokerage accounts.
- [Portfolio Charts](https://portfoliocharts.com) - Asset allocation research charts.
- [Portfolio Visualizer](https://www.portfoliovisualizer.com) - Historical portfolio testing and tactical models.
- [PortfolioMetrics](https://www.portfoliometrics.net) - Portfolio risk and performance analysis.
- [Portfolios Lab](https://portfolioslab.com) - Portfolio performance and risk analysis.
- [Riskalyze](https://www.nitrogenwealth.com) - Risk tolerance and portfolio risk scoring for advisers.
- [Simply Wall St](https://simplywall.st) - Visual portfolio analysis and stock research.
- [visualize-wealth](https://github.com/benjaminmgross/visualize-wealth) - Python library for portfolio construction and quantitative analysis.
- [Ziggma](https://ziggma.com/) - Portfolio analysis with quality and impact scores.

### Portfolio optimization libraries

- [cvxportfolio](https://github.com/cvxgrp/cvxportfolio) - Python library for multi-period portfolio optimization and backtesting.
- [DeepDow](https://github.com/jankrepl/deepdow) - Python portfolio optimisation with deep learning.
- [Eiten](https://github.com/tradytics/eiten) - Python toolkit of statistical and algorithmic portfolio strategies.
- [fAssets](https://cran.r-project.org/web/packages/fAssets/index.html) - R package for analysing and modelling financial assets.
- [FinQuant](https://github.com/fmilthaler/FinQuant) - Python program for portfolio management, analysis and optimization.
- [fortitudo.tech](https://github.com/fortitudo-tech/fortitudo.tech) - Python CVaR portfolio optimization with Entropy Pooling views and stress testing.
- [fPortfolio](https://cran.r-project.org/web/packages/fPortfolio/index.html) - R package for portfolio selection and optimization.
- [OLPS](https://github.com/OLPS/OLPS) - MATLAB toolbox for online portfolio selection algorithms.
- [OptimalPortfolios](https://github.com/ArturSepp/OptimalPortfolios) - Python construction and backtesting of optimised multi-asset portfolios.
- [Portfolio Optimizer](https://portfoliooptimizer.io/) - Web API for portfolio analysis and optimization.
- [PortfolioAllocation](https://github.com/lequant40/portfolio_allocation_js) - JavaScript library for constructing multi-asset portfolios.
- [PortfolioAnalytics](https://github.com/braverock/PortfolioAnalytics) - R package for constrained portfolio optimization using numerical methods.
- [PyPortfolioOpt](https://github.com/robertmartin8/PyPortfolioOpt) - Python library for efficient frontier, Black-Litterman and risk parity.
- [Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib) - Python portfolio optimization and strategic asset allocation library.
- [riskparity.py](https://github.com/convexfi/riskparity.py) - Python library for designing risk parity portfolios.
- [riskParityPortfolio](https://github.com/dppalomar/riskParityPortfolio) - R package for designing risk parity portfolios.
- [skfolio](https://github.com/skfolio/skfolio) - Python portfolio optimisation library built on scikit-learn.
- [sparseIndexTracking](https://github.com/dppalomar/sparseIndexTracking) - R package for designing sparse index tracking portfolios.
- [universal-portfolios](https://github.com/Marigold/universal-portfolios) - Python collection of online portfolio selection algorithms.

### Performance & risk analytics libraries

- [AlphaAssay](https://alphaassay.com) - Backtest validation service with a Deflated Sharpe Ratio calculator.
- [empyrical](https://github.com/quantopian/empyrical) - Python functions for common financial risk and performance metrics.
- [empyrical-reloaded](https://github.com/stefan-jansen/empyrical-reloaded) - Maintained Python fork of empyrical for risk and performance metrics.
- [ffn](https://github.com/pmorissette/ffn) - Python function library for financial performance measurement and analysis.
- [finance](https://pypi.org/project/finance/) - Python package for financial risk calculations using classes and operator overloading.
- [invinoveritas](https://api.babyblueviper.com) - Verification API with backtest overfitting and out-of-sample diagnostics.
- [jquantstats](https://github.com/Jebel-Quant/jquantstats) - Python portfolio analytics library offering a modern QuantStats alternative.
- [pa](https://cran.r-project.org/web/packages/pa/index.html) - R package for equity portfolio performance attribution.
- [PerformanceAnalytics](https://github.com/braverock/PerformanceAnalytics) - R package of econometric tools for performance and risk analysis.
- [pyfolio](https://github.com/quantopian/pyfolio) - Python portfolio performance and risk tear sheets from Quantopian.
- [pyfolio-reloaded](https://github.com/stefan-jansen/pyfolio-reloaded) - Maintained Python fork of pyfolio for portfolio and risk tear sheets.
- [pytrendseries](https://github.com/rafa-rod/pytrendseries) - Python library for detecting trends and drawdowns in time series.
- [qfrm](https://pypi.org/project/qfrm/) - Python object-oriented tools for measuring and visualizing financial instrument risk.
- [qis](https://github.com/ArturSepp/QuantInvestStrats) - Python performance analytics, portfolio backtesting and factsheet reporting.
- [QuantStats](https://github.com/ranaroussi/quantstats) - Python portfolio performance and risk analytics with tear sheets.
- [VisualPortfolio](https://github.com/wegamekinglc/VisualPortfolio) - Python tool for visualizing portfolio performance.

### Trading journals

- [autonomous-audit](https://pypi.org/project/autonomous-audit/) - Python tamper-evident audit log for AI trading agent decisions.
- [Chartlog](https://www.chartlog.com) - Trading journal that auto-imports trades.
- [Edgewonk](https://edgewonk.com) - Web-based trading journal and discipline analytics.
- [FX Blue](https://www.fxblue.com) - Forex trade analysis and MetaTrader tools.
- [Kinfo](https://kinfo.com) - Trading performance tracker with verified profiles.
- [KLinePic](https://klinepic.com/) - Turns trade records into annotated candlestick review charts.
- [Myfxbook](https://www.myfxbook.com) - Forex account analytics and verified track records.
- [StonkJournal](https://stonkjournal.com) - Free trading journal.
- [Trade Copilot](https://tradecopilot.app/) - AI trading journal for crypto with read-only exchange connections.
- [TradeBench](https://www.tradebench.com) - Free online trading journal.
- [Trademetria](https://trademetria.com) - Trading journal with strategy analytics.
- [TraderSync](https://tradersync.com) - Trading journal with broker import and AI feedback.
- [Tradervue](https://www.tradervue.com) - Trading journal with import and analysis.
- [TradesViz](https://www.tradesviz.com) - AI-assisted trade journal and market replay.
- [TradeZella](https://www.tradezella.com) - Trade journaling with replay and AI backtesting.
- [TradingDiary Pro](https://www.tradingdiarypro.com) - Desktop trading journal.
- [VantageGrid](https://vantagegrid.pro/) - Trade review workspace with CSV import and performance statistics.

### Position sizing & calculators

- [BabyPips Calculators](https://www.babypips.com/tools) - Forex pip, margin and position size calculators.
- [ChainHandbook Crypto Calculators](https://chainhandbook.com/tools/) - Calculators for crypto profit, break-even, DCA and staking.
- [DefiLPKit](https://defilpkit.com/) - Impermanent loss and yield calculator for concentrated liquidity pools.
- [Kelly-Criterion](https://github.com/deltaray-io/kelly-criterion) - Python implementation of the Kelly Criterion for position sizing.
- [Position Size Calculator EA](https://www.earnforex.com/metatrader-expert-advisors/Position-Size-Calculator/) - Open-source MetaTrader position sizing tool.
- [Prop Firm Risk Calculator](https://prop-firm-risk-calculator.vercel.app) - Position size and drawdown calculator for funded trading accounts.
- [Prop Trader Compass](https://otto-ships.github.io/prop-trader-compass/) - Interactive risk and payout calculator for futures and CFD prop traders.
- [QuantDojo Tools Hub](https://quantdojo.ai/tools/) - Web calculators for position size, Kelly, drawdown and expectancy.
- [RektCalc](https://rektcalc.com) - Crypto liquidation price, position size and funding rate calculators.
- [RIC Forex Trading Calculators](https://ricforex.com/en/calculators.html) - Forex and gold position size and drawdown recovery calculators.
- [ToolsNova](https://toolsnova.net) - Browser calculators for forex and gold position size, margin and pips.
- [trading-risk-math](https://yuratrading.com/tools/risk-of-ruin-calculator) - TypeScript library for risk of ruin and Monte Carlo simulation.

## Quant Research Libraries

Building blocks for quantitative research.

### Factor & alpha research

- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) - Reinforcement learning generation of formulaic alpha factor sets.
- [alphalens](https://github.com/quantopian/alphalens) - Python performance analysis of predictive alpha factors on stocks.
- [alphalens-reloaded](https://github.com/stefan-jansen/alphalens-reloaded) - Maintained Python fork of Alphalens for evaluating alpha factors.
- [ExpectedReturns](https://github.com/JustinMShea/ExpectedReturns) - R package for portfolio diversification methods and expected return paper replications.
- [Factor Weave](https://factorweave.com/) - Factor data and similarity screening API with daily factor rankings.
- [FactorAnalytics](https://github.com/braverock/FactorAnalytics) - R package fitting fundamental, time series and statistical factor models.
- [Genetic-Alpha](https://github.com/Morgansy/Genetic-Alpha) - Genetic programming generator of alpha factors.
- [GetAstockFactors](https://github.com/hugo2046/GetAstockFactors) - Code for fetching classic multi-factor model data for China A-shares.
- [QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha) - LLM and evolutionary framework for mining and backtesting alpha factors.
- [Spectre](https://github.com/Heerozh/spectre) - GPU-accelerated Python factor analysis library and backtester.
- [TorchQuantum](https://github.com/nymath/torchquantum) - PyTorch-based backtesting framework for alpha factor research.

### Time series & econometrics

- [ARCH](https://github.com/bashtage/arch) - Python ARCH and GARCH volatility models for financial time series.
- [fGarch](https://cran.r-project.org/web/packages/fGarch/index.html) - R package for conditional heteroskedasticity modelling of financial series.
- [lppls](https://github.com/Boulder-Investment-Technologies/lppls) - Python fitting of the Log-Periodic Power Law Singularity bubble model.
- [statsmodels](https://www.statsmodels.org/stable/) - Python statistical and econometric models widely used on market data.
- [timeSeries](https://cran.r-project.org/web/packages/timeSeries/index.html) - R classes for financial time series objects from Rmetrics.
- [tseries](https://cran.r-project.org/web/packages/tseries/index.html) - R package for time series analysis and computational finance.

### General quant toolkits

- [DRIP](https://lakshmidrip.github.io/DRIP/) - Java libraries for fixed income, asset allocation and transaction costs.
- [fBasics](https://cran.r-project.org/web/packages/fBasics/index.html) - R package for basic statistics of financial market data.
- [fecon235](https://github.com/rsvp/fecon235) - Python notebooks and tools for financial economics data and risk analysis.
- [finalytics](https://github.com/Nnamdi-sys/finalytics) - Rust library for financial data analysis.
- [Finance-Python](https://github.com/alpha-miner/Finance-Python) - Python tools for quantitative finance calculations.
- [gs-quant](https://github.com/goldmansachs/gs-quant) - Goldman Sachs Python toolkit for derivatives pricing and risk analysis.
- [pynance](https://github.com/GriffinAustin/pynance) - Python library for assembling and analyzing financial data.
- [quantcomponents](https://github.com/lsgro/quantcomponents) - Java components for quantitative finance and algorithmic trading.
- [quantmod](https://cran.r-project.org/web/packages/quantmod/index.html) - R framework for quantitative financial modelling and charting.
- [QuantPy](https://github.com/jsmidt/QuantPy) - Python framework for quantitative finance.
- [QuantScale](https://github.com/choucrifahed/quantscale) - Quantitative finance library in Scala.
- [Rmetrics](https://www.rmetrics.org) - R packages for computational finance and financial engineering.
- [RustQuant](https://github.com/avhz/RustQuant) - Rust library for quantitative finance, option pricing and stochastic processes.
- [tia](https://github.com/bpsmith/tia) - Python toolkit for financial data integration and analysis.
- [tidyquant](https://github.com/business-science/tidyquant) - R package bringing financial data and analysis into the tidyverse.

## AI for Markets

Machine learning and LLM tools built for trading and research.

### AI research assistants

- [Aiera](https://aiera.com) - AI event transcription and summaries for investors.
- [AlphaSense](https://www.alpha-sense.com/) - AI research across financial documents.
- [AnyModelBot](https://github.com/modelflare-ai/AnyModelBot) - Open-source desktop AI app for researching US equity filings.
- [BeeBee AI](https://www.beebee.ai) - AI summaries of earnings calls.
- [Boosted.ai](https://boosted.ai) - AI research assistant for institutional investors.
- [Daloopa](https://daloopa.com) - AI-built financial models and data sheets.
- [Danelfin](https://danelfin.com) - AI stock scores and rankings.
- [DeepVal](https://deepval.ai/en) - AI company research reports and tracking for US-listed stocks.
- [Hebbia](https://www.hebbia.com) - AI document analysis for finance teams.
- [Intellectia.AI](https://intellectia.ai/) - AI market research with monitored alerts.
- [iPulse AI](https://ipulseai.com/) - Hosted AI investment research with advisor reports and forecasts.
- [Kavout](https://www.kavout.com) - AI stock research and smart-money signals.
- [Octagon AI](https://octagonai.co) - Cited prediction market research and trading tools.
- [Perplexity Finance](https://www.perplexity.ai/finance) - AI answers with live market data.
- [Reflexivity](https://reflexivity.com) - AI market analysis for investors.
- [Stocknear](https://stocknear.com) - Open-source stock analysis platform.
- [StrategyQuant](https://strategyquant.com) - No-code algorithmic strategy generation and testing.
- [TraderSpy](https://traderspy.app/) - AI crypto futures alerts and whale position tracking.

### Trading agents

- [AgenticTrading](https://github.com/Open-Finance-Lab/AgenticTrading) - Academic framework and dataset for agent-based trading research.
- [AgentQuant](https://github.com/OnePunchMonk/AgentQuant) - Python agent framework for proposing and backtesting trading strategies.
- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) - Educational multi-agent LLM simulation of an investment team.
- [ai-hedge-fund-crypto](https://github.com/51bitquant/ai-hedge-fund-crypto) - Multi-timeframe LLM agent system for crypto trading.
- [ai-market-maker](https://github.com/olaxbt/ai-market-maker) - Multi-agent crypto trading stack with risk guard and paper trading.
- [AI-Trader](https://github.com/HKUDS/AI-Trader) - Agent-native platform where AI agents trade and share signals.
- [ai-trading-agent](https://github.com/Gajesh2007/ai-trading-agent) - LLM-driven trading agent that executes on Hyperliquid.
- [aiagents-stock](https://github.com/oficcejo/aiagents-stock) - Multi-agent analyst team for China A-share stocks.
- [Anthropic Financial Services](https://github.com/anthropics/financial-services) - Reference agents and skills from Anthropic for financial analysis work.
- [autogen-financial-analysis](https://github.com/liangdabiao/autogen-financial-analysis) - AutoGen multi-agent financial analysis with risk and factor models.
- [AutoHedge](https://github.com/The-Swarm-Corporation/AutoHedge) - Swarm-based agents for market analysis, risk and trade execution.
- [CloddsBot](https://github.com/alsk1992/CloddsBot) - Open-source AI trading agent for crypto and prediction markets.
- [ContestTrade](https://github.com/FinStep-AI/ContestTrade) - Multi-agent trading system where agents compete before each decision.
- [crypto-trading-arena](https://github.com/ryan-yuuu/crypto-trading-arena) - Arena where LLM agents compete on live crypto data.
- [CryptoTradingAgents](https://github.com/Tomortec/CryptoTradingAgents) - Multi-agent LLM framework for crypto trading.
- [daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis) - LLM stock analysis dashboard with news and scheduled notifications.
- [FenixAI Trading Bot](https://github.com/Ganador1/FenixAI_tradingBot) - Autonomous multi-agent trading bot designed for local LLMs.
- [FinanceHarness](https://github.com/Yijia-Xiao/FinanceHarness) - Autonomous financial research harness with cited point-in-time workflows.
- [FinMem-LLM-StockTrading](https://github.com/pipiku915/FinMem-LLM-StockTrading) - LLM trading agent research code with layered memory.
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) - Open-source LLM agent platform for financial analysis and research.
- [Inalpha](https://github.com/mirror29/inalpha) - Conversational multi-agent framework for factor-based trading research.
- [LangAlpha](https://github.com/ginlix-ai/LangAlpha) - Multi-agent investment research workbench built on LangGraph.
- [LiveTradeBench](https://github.com/ulab-uiuc/live-trade-bench) - Live-market evaluation benchmark for LLM trading agents.
- [LLM-TradeBot](https://github.com/EthanAlgoX/LLM-TradeBot) - Multi-agent crypto trading system with Binance execution.
- [LLM_trader](https://github.com/qrak/LLM_trader) - LLM paper-trading agent using chart images and memory of past trades.
- [MAHORAGA](https://github.com/ygwyg/MAHORAGA) - TypeScript trading agent driven by social sentiment analysis.
- [multi-agent-investment](https://github.com/flash131307/multi-agent-investment) - LLM agents gather equity evidence for math-based rating signals.
- [nofx](https://github.com/NoFxAiOS/nofx) - Self-hosted LLM trading terminal with risk limits, written in Go.
- [OpenAlice](https://github.com/TraderAlice/OpenAlice) - AI agent covering research, trade entry, holding and exit.
- [QuantGPT](https://github.com/Miasyster/QuantGPT) - Agent-driven factor research engine for China A-share stocks.
- [TradingAgents](https://github.com/TauricResearch/TradingAgents) - Multi-agent LLM framework for financial research and trading decisions.
- [TradingAgents-AShare](https://github.com/KylinMountain/TradingAgents-AShare) - Multi-agent LLM framework for China A-share analysis with web UI.
- [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) - Chinese multi-agent LLM trading framework for A-share, HK and US stocks.
- [ValueCell](https://github.com/ValueCell-ai/valuecell) - Multi-agent finance workspace with research, strategy and news agents.

### MCP servers & agent skills

- [akshare-one-mcp](https://github.com/zwldarren/akshare-one-mcp) - MCP server for Chinese stock market data built on AKShare.
- [Alpaca MCP Server](https://github.com/alpacahq/alpaca-mcp-server) - Official Alpaca MCP server for market data and order placement.
- [Alpha Bazaar Arena MCP](https://www.alphabazaar.ai/arena/connect) - Remote MCP server for a US stock paper trading arena.
- [Alpha Skills](https://github.com/VernonOY/alpha-skills) - Agent skills for discovering, backtesting and monitoring quantitative factors.
- [Alpha Vantage MCP](https://github.com/alphavantage/alpha_vantage_mcp) - Official Alpha Vantage MCP server for stocks, forex, crypto and options.
- [Bankless Onchain MCP](https://github.com/bankless/onchain-mcp) - MCP server for querying on-chain data and ERC-20 tokens.
- [Binance MCP](https://github.com/TermiX-official/binance-mcp) - MCP server for Binance trading and portfolio access.
- [Binance Skills Hub](https://github.com/binance/binance-skills-hub) - Binance's official agent skills for crypto research and trading.
- [Bitpont](https://www.bitpont.com/help/ai-agents/connect-bitpont-mcp/) - Hosted MCP server for token swap and bridge quotes.
- [BlockRun MCP](https://github.com/BlockRunAI/blockrun-mcp) - MCP server for paid realtime search, quotes and crypto data.
- [borsa-mcp](https://github.com/saidsurucu/borsa-mcp) - MCP server for Turkish BIST, US stock and fund data.
- [CCXT MCP](https://github.com/Nayshins/mcp-server-ccxt) - MCP server for crypto exchange market data through CCXT.
- [ChordSI](https://chordsi.xyz/) - Agent skills for crypto token safety checks and wallet analysis.
- [claude-equity-research](https://github.com/quant-sentiment-ai/claude-equity-research) - Claude Code skill that generates equity research reports.
- [claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) - Claude skills for US equity analysis, screening and portfolio work.
- [crypto-indicators-mcp](https://github.com/kukapay/crypto-indicators-mcp) - MCP server computing crypto technical indicators for AI trading agents.
- [DeFi Trading MCP](https://github.com/edkdev/defi-trading-mcp) - MCP server for agent-driven token trading across multiple blockchains.
- [DexPaprika MCP](https://github.com/coinpaprika/dexpaprika-mcp) - MCP server for decentralized exchange data across multiple blockchains.
- [DexTrading MCP](https://dextrading.com/mcp) - Hosted MCP server for on-chain copy-trading research and wallet reports.
- [digital-oracle](https://github.com/komako-workshop/digital-oracle) - Agent skill using public market data for macro scenario analysis.
- [dsh-quant](https://github.com/pengpengyi92/dsh-quant) - Agent plugin with quantitative research tools for DeepSeek Harness.
- [FinanceMCP](https://github.com/guangxiangdebizi/FinanceMCP) - MCP server connecting LLMs to Tushare and Binance market data.
- [Financial Datasets MCP Server](https://github.com/financial-datasets/mcp-server) - MCP server for financial statements, stock prices and market news.
- [Financial Modeling Prep MCP Server](https://github.com/imbenrabi/Financial-Modeling-Prep-MCP-Server) - MCP server exposing Financial Modeling Prep fundamentals and filings tools.
- [Fincept MCP](https://docs.fincept.in) - Hosted MCP server for market data, filings, backtests and paper trading.
- [finlab-ai](https://github.com/koreal6803/finlab-ai) - Agent skill for Taiwan stock strategy research and backtesting.
- [fred-mcp-server](https://github.com/stefanoamorelli/fred-mcp-server) - MCP server for Federal Reserve Economic Data time series.
- [GMGN Skills](https://github.com/GMGNAI/gmgn-skills) - Agent skills for on-chain token data and trade execution.
- [Helium MCP](https://heliumtrades.com/mcp-page/) - MCP and REST access to market data, options pricing and news.
- [IB_MCP](https://github.com/rcontesti/IB_MCP) - MCP server exposing Interactive Brokers market access to AI assistants.
- [interactive-brokers-mcp](https://github.com/code-rabi/interactive-brokers-mcp) - TypeScript MCP server for Interactive Brokers.
- [KOSPI/KOSDAQ MCP](https://github.com/dragon1086/kospi-kosdaq-stock-server) - MCP server for Korean KOSPI and KOSDAQ stock data.
- [Kraken CLI](https://github.com/krakenfx/kraken-cli) - Official Kraken command-line trading tool with built-in MCP server.
- [LLMQuant Data MCP](https://github.com/LLMQuant/data-mcp) - MCP server for quant research knowledge and US equity data.
- [Massive MCP Server](https://github.com/massive-com/mcp_massive) - Official MCP server for Massive (formerly Polygon.io) market data.
- [Maverick MCP](https://github.com/wshobson/maverick-mcp) - MCP server for personal stock analysis, indicators and screening.
- [mcp-aktools](https://github.com/aahl/mcp-aktools) - MCP server for stock and crypto data via AKShare.
- [mcp-cn-a-stock](https://github.com/elsejj/mcp-cn-a-stock) - MCP server for China A-share market data.
- [mcp-metatrader5-server](https://github.com/Qoyyuum/mcp-metatrader5-server) - MCP server for MetaTrader 5 quotes, history and trading.
- [metatrader-mcp-server](https://github.com/ariadng/metatrader-mcp-server) - MCP server letting AI assistants trade through MetaTrader 5.
- [Octagon MCP Server](https://github.com/OctagonAI/octagon-mcp-server) - MCP server for filings, earnings calls, financials and market research.
- [OKX Agent Skills](https://github.com/okx/agent-skills) - OKX's official repository of agent skills.
- [OKX Agent Trade Kit](https://github.com/okx/agent-trade-kit) - Official OKX MCP server for agent trading and order management.
- [OKX OnchainOS Skills](https://github.com/okx/onchainos-skills) - OKX agent skills for token discovery, quotes and DEX swaps.
- [opennews-mcp](https://github.com/6551Team/opennews-mcp) - MCP server aggregating financial and crypto news with AI scoring.
- [QuantConnect MCP Server](https://github.com/QuantConnect/mcp-server) - Official MCP server for writing, backtesting and deploying QuantConnect algorithms.
- [quantconnect-mcp](https://github.com/taylorwilsdon/quantconnect-mcp) - Community MCP server for QuantConnect research and workflow automation.
- [QVeris](https://github.com/QVerisAI/qveris-agent-toolkit) - Toolkit letting AI agents discover and call financial data capabilities.
- [Ryufin](https://ryufin.com/developers) - Remote MCP server with US stock facts drawn from SEC filings.
- [sec-edgar-mcp](https://github.com/stefanoamorelli/sec-edgar-mcp) - MCP server giving AI assistants access to SEC EDGAR filings.
- [Signal Brief](https://github.com/ChengTang1205/signal-brief) - RSS aggregator and MCP server for cross-language financial news.
- [Stock Expert AI Research](https://www.stockexpertai.com/mcp/research) - Hosted MCP server with US stock scores, screens and earnings.
- [Superior Skills](https://github.com/Superior-Trade/superior-skills) - Agent skills for building, backtesting and deploying Hyperliquid strategies.
- [Tapetide](https://tapetide.com) - Indian stock market data API and MCP server for NSE and BSE.
- [Tapetide MCP](https://github.com/Tapetide-hq/nse-bse-indian-stock-market-data-mcp) - MCP server for Indian NSE and BSE stock market data.
- [tasty-agent](https://github.com/ferdousbhai/tasty-agent) - Connects language model agents to tastytrade accounts for portfolio management.
- [ThsFund-Skill](https://github.com/Hithink-Tech-Org/ThsFund-Skill) - Agent skill and Python CLI for trading funds through Tonghuashun.
- [TraderWAI](https://traderwai.com) - Hosted MCP server for chart reading, drawing and backtesting.
- [Trading 212 Agent Skills](https://github.com/trading212-labs/agent-skills) - Official Trading 212 agent skill for portfolio data and orders.
- [trading_skills](https://github.com/staskh/trading_skills) - Agent skills for options analysis, scanning and IBKR portfolios.
- [Unhidea Research MCP](https://unhidea.com/en/mcp) - MCP service for sell-side research excerpts and analyst rating history.
- [yahoo-finance-mcp](https://github.com/Alex2Yang97/yahoo-finance-mcp) - MCP server for Yahoo Finance quotes, financials, options chains and news.
- [yfinance-mcp](https://github.com/narumiruna/yfinance-mcp) - Minimal MCP server for Yahoo Finance data.

### ML & RL frameworks for trading

- [Clairvoyant](https://github.com/anfederico/Clairvoyant) - Python library using social and historical cues to predict stock movement.
- [ElegantRL](https://github.com/AI4Finance-Foundation/ElegantRL) - PyTorch deep reinforcement learning library with massively parallel training.
- [FinRL-Meta](https://github.com/AI4Finance-Foundation/FinRL-Meta) - Market environments and datasets for financial reinforcement learning.
- [FinRL-Podracer](https://github.com/AI4Finance-Foundation/FinRL_Podracer) - Framework for massively parallel financial reinforcement learning training.
- [FinRL-X](https://github.com/AI4Finance-Foundation/FinRL-Trading) - Modular infrastructure for AI trading research, backtesting and execution.
- [Kronos](https://github.com/shiyu-coder/Kronos) - Pretrained foundation model for forecasting financial candlestick sequences.
- [ml-quant-trading](https://github.com/initial-d/ml-quant-trading) - PyTorch research stack for multi-factor models, optimization and backtesting.
- [mlfinpy](https://github.com/baobach/mlfinpy) - Python utilities for financial machine learning labeling and feature engineering.
- [purgedcv](https://github.com/eslazarev/purged-cross-validation) - Purged and combinatorial cross-validation compatible with scikit-learn.
- [Qbot](https://github.com/UFund-Me/Qbot) - AI quant platform for research, backtesting and live trading.

### Financial LLMs & NLP

- [DayTradingBench](https://daytradingbench.com) - Live benchmark comparing LLM trading performance on stock indices.
- [DeepFund](https://github.com/HKUSTDial/DeepFund) - Live benchmark for LLM fund investment decisions.
- [DISC-FinLLM](https://github.com/FudanDISC/DISC-FinLLM) - Chinese financial LLM from Fudan University with expert fine-tuning.
- [Fin-R1](https://github.com/SUFE-AIFLM-Lab/Fin-R1) - Financial reasoning language model based on Qwen.
- [Finance Agent Benchmark](https://github.com/vals-ai/finance-agent) - Benchmark task suite for evaluating finance agents.
- [FinBERT](https://github.com/ProsusAI/finBERT) - Pretrained BERT model for financial text sentiment analysis.
- [FinGLM](https://github.com/MetaGLM/FinGLM) - Chinese financial LLM project with annual report datasets.
- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT) - Open-source financial large language models with released weights.
- [FinNLP](https://github.com/AI4Finance-Foundation/FinNLP) - Toolkit for collecting and processing financial news and social media text.
- [InvestLM](https://github.com/AbaciNLP/InvestLM) - Investment-focused language model fine-tuned on financial data.
- [PIXIU](https://github.com/The-FinAI/PIXIU) - Financial language models, instruction data and evaluation benchmark.
- [XuanYuan](https://github.com/Duxiaoman-DI/XuanYuan) - Chinese financial chat model from Du Xiaoman.

## Crypto & On-chain

Crypto-specific analytics.

### On-chain analytics

- [Arkham](https://intel.arkm.com) - Wallet and entity tracking on-chain.
- [Artemis](https://www.artemis.xyz) - Cross-chain fundamentals dashboards.
- [AtlasYield](https://atlasyield.club) - DeFi vault scoring with a read-only API.
- [Bitcoin Visuals](https://bitcoinvisuals.com/) - Charts of Bitcoin network and technical statistics.
- [Blockchain.com Charts](https://www.blockchain.com/charts) - Charts of Bitcoin network activity, mining and market statistics.
- [Bubblemaps](https://bubblemaps.io) - Visual token holder distribution maps.
- [CryptoKeyhole](https://cryptokeyhole.com/data-access/) - Bitcoin and Ethereum on-chain metrics plus derivatives data via API.
- [DeBank](https://debank.com) - DeFi wallet and portfolio tracker.
- [DefiLlama](https://defillama.com) - DeFi total value locked and protocol analytics.
- [Dune](https://dune.com) - SQL-based on-chain analytics and dashboards.
- [Etherscan](https://etherscan.io) - Ethereum block explorer and analytics.
- [Glassnode](https://glassnode.com) - On-chain market intelligence for Bitcoin and Ethereum.
- [Lookonchain](https://www.lookonchain.com) - Tracker of notable on-chain wallet moves.
- [Messari](https://messari.io) - Crypto research and asset data.
- [Nansen](https://www.nansen.ai) - On-chain wallet intelligence and trade tools.
- [Perly Charts](https://charts.perly.io/) - Bitcoin on-chain, cycle, ETF flow and macro charts.
- [Perpex](https://perpex.co/) - Hyperliquid wallet analytics, whale tracking and trading app.
- [Token Terminal](https://tokenterminal.com) - Financial metrics for crypto protocols.
- [TronOrb](https://tronorb.com/) - TRON analytics covering USDT transfer costs, TVL and exchange reserves.
- [Wealthville](https://wealthville.net) - DeFi liquidity pool scoring through REST API and MCP.
- [Whale Alert](https://whale-alert.io) - Alerts for large crypto transactions.
- [Woobull Charts](https://woocharts.com) - Web charts of Bitcoin valuation and price models.
- [XRPL.to](https://xrpl.to) - XRP Ledger token explorer with prices, holders and API.
- [Zerion](https://zerion.io) - DeFi portfolio tracker and wallet.

### Crypto portfolio trackers

- [CoinStats](https://coinstats.app) - Crypto portfolio tracker across wallets and exchanges.
- [CoinTracking](https://cointracking.info) - Crypto portfolio tracking and tax reporting.
- [EverHill AI](https://everhill.ai/) - AI news analysis beside read-only crypto exchange portfolio tracking.
- [Perly App](https://perly.io/app) - Bitcoin cost basis and profit tracker from imported trades.
- [QuantumPools](https://quantumpools.io) - Bookkeeping for concentrated liquidity positions on EVM and Solana.
- [Rotki](https://rotki.com) - Open-source local crypto portfolio tracker.
- [TrueHold](https://www.truehold.xyz) - Tracks wallets, exchange accounts and perpetual positions in one view.

### Token research & market intelligence

- [CEXQA](https://cexqa.com/) - Chinese-language lookup for exchange listings, withdrawal fees and networks.
- [ChartsGG](https://chartsgg.com/) - Crypto derivatives charts for liquidations, funding and open interest.
- [CoinAbe](https://coinabe.com/) - Compares net USDT costs across Brazil, Mexico and Taiwan.
- [Coindar](https://coindar.org/) - Calendar of upcoming cryptocurrency project events.
- [Coinfarm Online](https://www.coinfarm.online/) - Long and short position information for crypto derivatives markets.
- [coinglee](https://coinglee.com/en/) - Tracks USDT peer-to-peer price premiums across local fiat markets.
- [CoinGree](https://coingree.com/) - Crypto exchange fee calculator and comparison with funding data.
- [CoinMarketCal](https://coinmarketcal.com) - Crypto event calendar.
- [CryptoMiso](https://www.cryptomiso.com/) - Ranks cryptocurrency projects by GitHub commit history.
- [CryptoPanic](https://cryptopanic.com) - Crypto news aggregator with sentiment votes.
- [CryptoTrueCost](https://cryptotruecost.com/) - Compares total cost of buying crypto across exchanges.
- [Datamish](https://datamish.com/) - Charts of long, short and liquidation data on crypto exchanges.
- [dexgc](https://dexgc.com/en/) - Perpetual funding rate comparison with holding cost and liquidation calculators.
- [Greeks.live](https://greeks.live) - Crypto options trading and analytics tools.
- [Guava Wallet Intelligence](https://www.guavaintel.com) - Token honeypot, rug pull and wallet risk checks with API.
- [HostDeFi](https://hostdefi.com/) - Token safety scanner based on on-chain checks.
- [loweef Crypto Futures Fee Index](https://loweef.io/en/crypto-futures-fee-index/) - Comparison of crypto futures maker and taker fees across exchanges.
- [PerShare](https://pershare.cc) - Valuation metrics for companies holding crypto treasuries.
- [PreReason](https://www.prereason.com) - Bitcoin and macro market briefings through REST and MCP.
- [Sharpe](https://www.sharpe.ai/) - Crypto research terminal and API covering funding rates and derivatives.
- [StrictScore](https://strictscore.com/) - AI-generated fundamental ratings and risk scores for crypto coins.
- [The Block Data](https://www.theblock.co/data) - Crypto market and on-chain charts.
- [TickCadence](https://tickcadence.com/) - Calendar of token unlocks, US macro releases and exchange listings.
- [Velo](https://velo.xyz) - Crypto derivatives and options data dashboards.

## Tax & Reporting

Capital gains and tax tools.

### Tax software

- [CoinLedger](https://coinledger.io) - Crypto tax software.
- [CoinTracker](https://www.cointracker.io) - Crypto tax and portfolio tracker.
- [Form8949.com](https://www.form8949.com) - Generates Form 8949 from broker data.
- [GainsKeeper](https://www.gainskeeper.com) - Capital gains and wash sale tracking.
- [Green Trader Tax](https://greentradertax.com) - Tax guides and services for traders.
- [Koinly](https://koinly.io) - Crypto tax calculator and reports.
- [TokenTax](https://tokentax.co) - Crypto tax software and filing service.
- [TradeLog](https://tradelog.com) - Trader tax reporting with wash-sale adjustments.
- [ZenLedger](https://zenledger.io) - Crypto tax software.

## Contributing

Know a tool that belongs here, or see an entry that is wrong? [Open an issue](../../issues/new/choose) or send a pull request. The rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclosure

Every link in this list goes straight to the tool's own website or repository. None of them is an affiliate link. A tool cannot pay to be listed here.

Nothing here is investment advice.

## License

[CC0 1.0](LICENSE). The list is in the public domain.
