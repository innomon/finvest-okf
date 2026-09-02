---
okf_version: "0.2"
---

# Financial Investment Knowledgebase (OKF)

Welcome to the **Public Financial Investment Knowledgebase**, built using the [Open Knowledge Format (OKF) v0.2 specification](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md).

This bundle contains curated, human-readable, and machine-verifiable knowledge covering asset classes, financial metrics, valuation methodologies, investment playbooks, attested financial computations, and operational agent skills.

## Knowledge Catalog

### Asset Classes
* [Equities](/asset-classes/equities.md) - Overview of common and preferred equity instruments, ownership rights, and valuation dynamics.
* [Fixed Income](/asset-classes/fixed-income.md) - Debt securities including government, corporate bonds, yield curves, and interest rate sensitivity.
* [Real Estate](/asset-classes/real-estate.md) - Commercial and residential real estate, REITs, and physical property investment metrics.
* [Commodities](/asset-classes/commodities.md) - Hard and soft commodities, futures contracts, hedging, and macro supply/demand drivers.
* [Crypto Assets](/asset-classes/crypto-assets.md) - Digital assets, blockchain tokens, decentralized finance (DeFi), and crypto valuation frameworks.

### Valuation Methodologies
* [Discounted Cash Flow (DCF)](/valuations/dcf-valuation.md) - Intrinsic valuation based on projected future free cash flows discounted at WACC.
* [Comparable Company Analysis](/valuations/comparable-company-analysis.md) - Relative valuation using market multiples (P/E, EV/EBITDA, EV/Sales).
* [Weighted Average Cost of Capital (WACC)](/valuations/wacc.md) - Calculation of a firm's cost of capital weighting debt and equity costs.
* [Relative Valuation Framework](/valuations/relative-valuation.md) - Valuation methodology comparing asset pricing using market multiples (P/E, EV/EBITDA, EV/Sales) adjusted for growth and risk.
* [Real Options Valuation Framework](/valuations/real-options-valuation.md) - Valuation framework applying Black-Scholes option pricing to corporate real options, patents, undeveloped reserves, and distressed equity.
* [Black-Scholes Option Pricing Framework](/valuations/black-scholes-model.md) - Analytical European option valuation based on no-arbitrage continuous-time replication.

### Financial Metrics & Ratios
* [Sharpe Ratio](/metrics/sharpe-ratio.md) - Risk-adjusted return measure comparing excess return to standard deviation.
* [Compound Annual Growth Rate (CAGR)](/metrics/cagr.md) - Geometric progression ratio providing constant rate of return over a time period.
* [Return on Invested Capital (ROIC)](/metrics/roic.md) - Profitability metric measuring return generated on total capital invested.
* [Free Cash Flow (FCF)](/metrics/free-cash-flow.md) - Operating cash flow minus capital expenditures available to security holders.
* [Price-to-Earnings Ratio (P/E)](/metrics/pe-ratio.md) - Valuation ratio comparing share price to earnings per share.
* [Dividend Yield](/metrics/dividend-yield.md) - Annual dividend payouts relative to market share price.
* [Equity Risk Premium (ERP)](/metrics/equity-risk-premium.md) - Measure of excess return required over risk-free rate, introducing Damodaran implied ERP and Country Risk Premium (CRP).
* [Reinvestment Rate & Fundamental Growth](/metrics/reinvestment-rate.md) - Capital reinvestment metric linking EBIT(1-t) retention, ROIC, and fundamental organic growth rates.
* [Implied Volatility (IV)](/metrics/implied-volatility.md) - Forward-looking market risk metric derived by inverting Black-Scholes from option market clearing prices.

### Investment Playbooks & Strategies
* [Aswath Damodaran Valuation Master Playbook](/playbooks/damodaran-valuation-playbook.md) - Master valuation framework synthesizing DCF, narrative-to-numbers, growth estimation, relative multiples, implied ERP, and real options.
* [James H. Simons: Quantitative Investment & Model Infrastructure](/playbooks/math2money.md) - Master interview transcript, executive summary, and key takeaways from James Simons on quantitative model building, talent acquisition, culture, and research philanthropy.
* [Quantitative Finance: Foundations & Portfolio Optimization](/playbooks/quantitative-finance-intro.md) - Quantitative investment playbook covering stationary return distributions, pair trading, and mean-variance optimization.
* [Value Investing Framework](/playbooks/value-investing-framework.md) - Fundamental analysis strategy focusing on intrinsic value margin of safety.
* [Portfolio Rebalancing](/playbooks/portfolio-rebalancing.md) - Systematic strategy for resetting target asset allocation weights to control risk.
* [Risk Management & Position Sizing](/playbooks/risk-management.md) - Stop loss strategies, Value at Risk (VaR), and capital allocation principles.
* [Narrative and Numbers Framework](/playbooks/narrative-and-numbers.md) - Playbook connecting qualitative business strategy stories with quantitative DCF valuation inputs.
* [Young Growth & Tech Company Valuation](/playbooks/young-growth-valuation.md) - Valuation playbook for early-stage and high-growth companies with operating losses and survival risk.
* [Rules-Based Intraday Options Strategy](/playbooks/upserge-option-trading.md) - Intraday options buying framework using Put-Call Ratio (PCR), Open Interest imbalance, VWAP entries, and high-gamma strike selection.

### Markets & Exchanges
* [Equity Markets](/markets/equity-markets.md) - Public stock exchanges, liquidity tiers, primary/secondary offerings, and market structure.
* [Bond Markets](/markets/bond-markets.md) - Over-the-counter debt markets, sovereign debt auctions, credit ratings, and yield spreads.

### Attested Computations
* [CAGR Computation](/computations/cagr-calc.md) - Sanctioned computation to calculate Compound Annual Growth Rate.
* [WACC Computation](/computations/wacc-calc.md) - Attested computation for Weighted Average Cost of Capital.
* [Sharpe Ratio Computation](/computations/sharpe-ratio-calc.md) - Sanctioned formula execution for risk-adjusted Sharpe Ratio.
* [DCF Valuation Model](/computations/dcf-calc.md) - Attested multi-stage Discounted Cash Flow calculation model.
* [Synthetic Credit Rating Computation](/computations/synthetic-rating-calc.md) - Attested calculation mapping firm interest coverage ratios to Damodaran synthetic credit ratings and default spreads.

### Agent Skills & References
* [OKF Taxonomy Specification](/references/taxonomy.md) - Single canonical taxonomy specification defining concept types, directory structures, YAML frontmatter schemas, link conventions, and ingestion rules.
* [References Directory](/references/index.md) - Operational attesters, skill specifications, and schemas.
* [Beancount Accounting Skill](/references/skills/beancount-accounting/SKILL.md) - Financial double-entry ledger management and reporting workflows.
* [Financial PDF Processor Skill](/references/skills/pdf-processor/SKILL.md) - PDF extraction of financial reports, prospectuses, and statement tables.
* [OKF Ingest Skill](/references/skills/ingest/SKILL.md) - Automatic scratch folder ingestion and taxonomy formatting (`/ingest`).
* [OKF Visualize Skill](/references/skills/visualize/SKILL.md) - Graph compilation of knowledgebase topology (`/visualize`).
* [OKF Validate Skill](/references/skills/validate/SKILL.md) - OKF v0.2 spec auditor and link integrity validator (`/validate`).
* [Markdown to PDF Skill](/references/skills/md-to-pdf/SKILL.md) - Report compilation converting Markdown briefs to PDF format.
* [Markdown to EPUB Skill](/references/skills/md-to-epub/SKILL.md) - E-book compilation converting Markdown guides to EPUB.
