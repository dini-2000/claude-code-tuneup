# Finance and markets

Analysis, filings, earnings and market data: 68 skills in 5 packs. `./setup.sh --pack=finance` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Financial analysis and valuation

`./setup.sh --pack=finance/analysis` adds 6 skills: models, ratios, DCF and investment cases. It also puts `financial-analyst` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`business-investment-advisor`](../skills/business-investment-advisor/SKILL.md) | Business investment analysis and capital allocation advisor. |
| [`finance-skills`](../skills/finance-skills/SKILL.md) | Router/index for the 2 finance skills bundled in this plugin: financial-analyst (ratio analysis, DCF valuation, budget variance, rolling forecasts) and... |
| [`financial-analyst`](../skills/financial-analyst/SKILL.md) | Performs financial ratio analysis, DCF valuation, budget variance analysis, and rolling forecast construction for strategic decision-making |
| [`financial-analyst-master`](../skills/financial-analyst-master/SKILL.md) | Comprehensive equity research analyst skill that orchestrates all Octagon financial analysis skills. |
| [`market-analyst-master`](../skills/market-analyst-master/SKILL.md) | Comprehensive market analyst skill that orchestrates all Octagon stock performance and market data skills. |
| [`research-finance`](../skills/research-finance/SKILL.md) | Use when managing the money for an internal R&D program or portfolio — building a multi-period program budget with the F&A (indirect) split, tracking burn rate... |

## SEC filings

`./setup.sh --pack=finance/filings` adds 14 skills: 10-K, 10-Q, 8-K, S-1 and proxy analysis.

| Skill | What it does |
|---|---|
| [`sec-10k-analysis`](../skills/sec-10k-analysis/SKILL.md) | Analyze 10-K annual filings for public companies using Octagon MCP. |
| [`sec-10q-analysis`](../skills/sec-10q-analysis/SKILL.md) | Analyze 10-Q quarterly filings for public companies using Octagon MCP. |
| [`sec-8k-analysis`](../skills/sec-8k-analysis/SKILL.md) | Analyze 8-K filings to extract material events and corporate changes using Octagon MCP. |
| [`sec-analyst-master`](../skills/sec-analyst-master/SKILL.md) | Comprehensive SEC filing analyst skill that orchestrates all Octagon SEC analysis skills. |
| [`sec-annual-comparison`](../skills/sec-annual-comparison/SKILL.md) | Compare key metrics and disclosures between annual 10-K filings using Octagon MCP. |
| [`sec-business-desc-analysis`](../skills/sec-business-desc-analysis/SKILL.md) | Extract and analyze business descriptions and competitive landscape from SEC filings using Octagon MCP. |
| [`sec-corp-governance`](../skills/sec-corp-governance/SKILL.md) | Review corporate governance practices and board composition from SEC filings using Octagon MCP. |
| [`sec-debt-covenant`](../skills/sec-debt-covenant/SKILL.md) | Analyze debt covenants and credit agreement terms from SEC filings using Octagon MCP. |
| [`sec-footnotes-analysis`](../skills/sec-footnotes-analysis/SKILL.md) | Analyze footnotes and accounting policies from SEC filings using Octagon MCP. |
| [`sec-mda-analysis`](../skills/sec-mda-analysis/SKILL.md) | Analyze Management Discussion and Analysis (MD&A) sections from SEC filings using Octagon MCP. |
| [`sec-proxy-analysis`](../skills/sec-proxy-analysis/SKILL.md) | Analyze proxy statements (DEF 14A) to extract executive compensation, governance information, and shareholder voting matters using Octagon MCP. |
| [`sec-risk-factors`](../skills/sec-risk-factors/SKILL.md) | Extract and summarize risk factors from SEC filings using Octagon MCP. |
| [`sec-s1-analysis`](../skills/sec-s1-analysis/SKILL.md) | Analyze S-1 registration statements for IPOs using Octagon MCP. |
| [`sec-segment-reporting`](../skills/sec-segment-reporting/SKILL.md) | Analyze business segment performance and reporting from SEC filings using Octagon MCP. |

## Earnings calls

`./setup.sh --pack=finance/earnings` adds 13 skills: guidance, sentiment and analyst questions from calls.

| Skill | What it does |
|---|---|
| [`earnings-analyst-master`](../skills/earnings-analyst-master/SKILL.md) | Comprehensive earnings call analyst skill that orchestrates all Octagon earnings analysis skills. |
| [`earnings-analyst-questions`](../skills/earnings-analyst-questions/SKILL.md) | Identify key themes and concerns raised by analysts during earnings calls, including specific analyst attribution and topic categorization. |
| [`earnings-call-analysis`](../skills/earnings-call-analysis/SKILL.md) | Analyze earnings call transcripts to extract forward-looking guidance, strategic focus areas, supply chain insights, and generate follow-up questions for... |
| [`earnings-call-insights`](../skills/earnings-call-insights/SKILL.md) | Analyze earnings call transcripts to extract key insights about future guidance, strategic priorities, management commentary, and market signals. |
| [`earnings-capital-allocation`](../skills/earnings-capital-allocation/SKILL.md) | Extract management's commentary on capital allocation, investment priorities, shareholder returns, and strategic investments from earnings call transcripts. |
| [`earnings-conf-call-sentiment`](../skills/earnings-conf-call-sentiment/SKILL.md) | Analyze the overall sentiment and tone of management during earnings conference calls, including confidence levels, optimism indicators, and forward-looking... |
| [`earnings-cost-mgmt`](../skills/earnings-cost-mgmt/SKILL.md) | Analyze cost reduction initiatives and operational efficiency measures from earnings transcripts, including headcount actions, facility consolidation, and... |
| [`earnings-financial-guidance`](../skills/earnings-financial-guidance/SKILL.md) | Extract and analyze financial guidance and forward-looking statements from earnings transcripts, including segment guidance, risk factors, and guidance vs. |
| [`earnings-market-expansion`](../skills/earnings-market-expansion/SKILL.md) | Identify market expansion and geographic growth plans discussed in earnings calls, including new market launches, international expansion, and product... |
| [`earnings-mgmt-comments`](../skills/earnings-mgmt-comments/SKILL.md) | Extract management's commentary on specific topics from earnings call transcripts, including product development, strategy, competitive positioning, and... |
| [`earnings-product-pipeline`](../skills/earnings-product-pipeline/SKILL.md) | Extract product development and pipeline updates from earnings calls, including clinical trial progress, regulatory submissions, and launch timelines. |
| [`earnings-qa-analysis`](../skills/earnings-qa-analysis/SKILL.md) | Analyze the Q&A section of earnings call transcripts for strategic insights, analyst concerns, and management responses on key topics. |
| [`earnings-revenue-guidance`](../skills/earnings-revenue-guidance/SKILL.md) | Extract specific revenue guidance and growth projections from earnings call transcripts, including segment breakdown, constant currency adjustments, and M&A... |

## Market data

`./setup.sh --pack=finance/market-data` adds 33 skills: quotes, statements, ratios and ratings (most need the Octagon data MCP).

| Skill | What it does |
|---|---|
| [`analyst-estimates`](../skills/analyst-estimates/SKILL.md) | Retrieve analyst financial estimates including Revenue and EPS projections with low/high ranges and analyst coverage. |
| [`balance-sheet`](../skills/balance-sheet/SKILL.md) | Retrieve detailed balance sheet statement data including Total Assets, Current Assets, Non-Current Assets, Liabilities, Equity, and Net Debt for public... |
| [`balance-sheet-growth`](../skills/balance-sheet-growth/SKILL.md) | Retrieve year-over-year growth in balance sheet items including Total Assets, Total Liabilities, Shareholders Equity, Cash, and Inventories. |
| [`batch-market-cap`](../skills/batch-market-cap/SKILL.md) | Retrieve market capitalization data for multiple companies at once using Octagon MCP. |
| [`cash-flow-growth`](../skills/cash-flow-growth/SKILL.md) | Retrieve year-over-year growth in cash flow metrics including Operating Cash Flow, Free Cash Flow, and Net Cash Flow. |
| [`cash-flow-statement`](../skills/cash-flow-statement/SKILL.md) | Retrieve real-time or historical cash flow statement data including Net Income, Operating Cash Flow, Investing Cash Flow, Financing Cash Flow, Free Cash Flow... |
| [`commodities-list`](../skills/commodities-list/SKILL.md) | Retrieve the full catalog of tradable commodities across energy, metals, and agriculture using Octagon MCP. |
| [`commodities-quote`](../skills/commodities-quote/SKILL.md) | Retrieve real-time commodity price quotes using Octagon MCP. |
| [`company-market-cap`](../skills/company-market-cap/SKILL.md) | Retrieve market capitalization data for a single company using Octagon MCP. |
| [`esg-benchmark-comparison`](../skills/esg-benchmark-comparison/SKILL.md) | Retrieve ESG benchmark comparison metrics by sector using Octagon MCP. |
| [`esg-ratings`](../skills/esg-ratings/SKILL.md) | Retrieve ESG ratings and scores using Octagon MCP. |
| [`financial-growth`](../skills/financial-growth/SKILL.md) | Retrieve comprehensive year-over-year growth in key financial metrics including Revenue, Gross Profit, Operating Income, Net Income, EPS, and Free Cash Flow. |
| [`financial-health-scores`](../skills/financial-health-scores/SKILL.md) | Retrieve financial health scores including Altman Z-Score and Piotroski Score for public companies. |
| [`financial-metrics-analysis`](../skills/financial-metrics-analysis/SKILL.md) | Analyze year-over-year growth in income statement items and financial metrics using Octagon MCP. |
| [`forex-list`](../skills/forex-list/SKILL.md) | Retrieve a full listing of actively traded currency pairs in the global forex market using Octagon MCP. |
| [`historical-financial-ratings`](../skills/historical-financial-ratings/SKILL.md) | Retrieve historical financial ratings and key metric scores over time using Octagon MCP. |
| [`historical-market-cap`](../skills/historical-market-cap/SKILL.md) | Retrieve historical market capitalization data for any stock using Octagon MCP. |
| [`income-statement`](../skills/income-statement/SKILL.md) | Retrieve real-time income statement data including Revenue, Net Income, and EPS Diluted for public companies. |
| [`income-statement-growth`](../skills/income-statement-growth/SKILL.md) | Retrieve year-over-year growth in income statement items including Revenue, Gross Profit, Operating Income, Net Income, and EPS Diluted. |
| [`industry-pe-ratios`](../skills/industry-pe-ratios/SKILL.md) | Retrieve industry-specific P/E ratios using Octagon MCP. |
| [`industry-performance-snapshot`](../skills/industry-performance-snapshot/SKILL.md) | Retrieve a daily overview of industry performance using Octagon MCP. |
| [`price-target-consensus`](../skills/price-target-consensus/SKILL.md) | Retrieve consensus price targets for any stock using Octagon MCP. |
| [`price-target-summary`](../skills/price-target-summary/SKILL.md) | Retrieve analysts' price target summary for any stock using Octagon MCP. |
| [`ratings-snapshot`](../skills/ratings-snapshot/SKILL.md) | Retrieve ratings snapshot with overall rating and key metric scores including DCF, ROE, ROA, Debt-to-Equity, P/E, and P/B for public companies. |
| [`revenue-geographic-segmentation`](../skills/revenue-geographic-segmentation/SKILL.md) | Retrieve detailed revenue breakdown by geographic segment for public companies. |
| [`revenue-product-segmentation`](../skills/revenue-product-segmentation/SKILL.md) | Retrieve detailed revenue breakdown by product segment for public companies. |
| [`sector-pe-ratios`](../skills/sector-pe-ratios/SKILL.md) | Retrieve sector P/E ratios using Octagon MCP. |
| [`sector-performance-snapshot`](../skills/sector-performance-snapshot/SKILL.md) | Retrieve a snapshot of market sector performance using Octagon MCP. |
| [`stock-grades`](../skills/stock-grades/SKILL.md) | Retrieve the latest stock grades and ratings from top analysts and financial institutions using Octagon MCP. |
| [`stock-historical-index`](../skills/stock-historical-index/SKILL.md) | Retrieve full historical end-of-day price data for market indices using Octagon MCP. |
| [`stock-performance`](../skills/stock-performance/SKILL.md) | Retrieve stock price data and performance metrics using Octagon MCP. |
| [`stock-price-change`](../skills/stock-price-change/SKILL.md) | Retrieve stock price change statistics across multiple time periods using Octagon MCP. |
| [`stock-quote`](../skills/stock-quote/SKILL.md) | Retrieve real-time stock quotes using Octagon MCP. |

## Prediction markets

`./setup.sh --pack=finance/trading` adds 2 skills: prediction-market research and trading tools.

| Skill | What it does |
|---|---|
| [`kalshi-trading-bot-cli`](../skills/kalshi-trading-bot-cli/SKILL.md) | Operate the Kalshi Trading Bot CLI for prediction-market research, edge discovery, basket construction, backtesting, portfolio monitoring, and guarded trade... |
| [`prediction-markets-analysis`](../skills/prediction-markets-analysis/SKILL.md) | Generate deep research reports on prediction market events using the Octagon Prediction Markets Agent. |
