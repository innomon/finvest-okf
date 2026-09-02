---
type: Playbook
title: Rules-Based Intraday Options Strategy
description: Data-driven intraday options buying framework by CA Nitin Murarka using Put-Call Ratio (PCR), Open Interest imbalance, VWAP entries, and high-gamma strike selection.
tags: [playbook, options-trading, intraday-trading, put-call-ratio, open-interest, vwap, options-buying, risk-management]
status: stable
stale_after: 2028-12-31
generated: { by: human:finvest-ingest, at: 2026-09-02T16:03:33.451197+05:30 }
---

# Rules-Based Intraday Options Strategy: CA Nitin Murarka

**Source**: [Stop Gambling In Options Try This Rules‑Based Intraday Options Strategy | Ft. CA Nitin Murarka](https://www.youtube.com/watch?v=u_TGW73x9Uk)  
**Channel / Speaker**: Upsurge Club / CA Nitin Murarka (Head of Research - Derivatives, regular analyst on Zee Business)  
**Host**: Himanshu Arora  
**Duration**: 59:57  

---

## 1. Executive Summary & Core Concepts

In this masterclass podcast hosted by **Upsurge Club**, seasoned derivatives market veteran **CA Nitin Murarka** (over 20 years of institutional derivatives and Nifty options research) presents a systematic, non-discretionary, rules-based intraday options buying framework.

### The Core Problem: Why Retail Option Buyers Fail
- Over 90% of retail option buyers lose capital by treating options like lottery tickets.
- Retail traders typically:
  1. Buy cheap out-of-the-money (OTM) options with negligible delta, hoping for sudden explosive moves.
  2. Chase momentum far above fair value (buying extended green candles).
  3. Carry unhedged long option positions overnight, falling victim to overnight theta decay and unexpected gap openings.
  4. Rely purely on lagging technical chart indicators rather than live supply-demand order inventory.

### The Solution: A Data-Driven Rules Engine
CA Nitin Murarka details an intraday framework boasting a **~70% empirical win rate** across 6–7 years of live market execution (yielding consistently positive monthly net returns across 18+ consecutive months). The framework eliminates emotional bias and subjective chart interpretation by combining:
1. **Time Filtering**: Enforcing a strict observation period from 09:15 AM to 11:00 AM before taking trades.
2. **Open Interest (OI) Imbalance**: Using intraday Put-Call Ratio (PCR based on Change in OI) to detect institutional bias.
3. **Institutional Fair-Value Entry**: Entering exclusively at or near the Volume-Weighted Average Price (VWAP) of the option contract.
4. **Greek-Optimized Strike Selection**: Trading options with high gamma and delta between **0.30 and 0.38** (typically priced between ₹60 and ₹100).
5. **Structural Risk Management**: Anchoring stop-losses at the option's Day Low (LOD) to prevent algorithmic stop-hunting, targeting 10–15 points per trade with a 1:1.5 to 1:2 risk-to-reward ratio.

```mermaid
flowchart TD
    A[Market Opens 09:15 AM] --> B[Observation Window: 09:15 AM - 11:00 AM]
    B --> C{Time >= 11:00 AM?}
    C -- No --> B
    C -- Yes --> D[Calculate Intraday PCR = Put Change in OI / Call Change in OI]
    D --> E{Evaluate PCR Ratio}
    E -- "PCR < 0.75" --> F[Bearish Bias: Look for PUT Buying]
    E -- "PCR > 1.25" --> G[Bullish Bias: Look for CALL Buying]
    E -- "0.80 <= PCR <= 1.20" --> H[Neutral / Rangebound: NO TRADE]
    F --> I[Select Strike: Delta 0.30-0.38 / High Gamma / Premium ₹60-₹100]
    G --> I
    I --> J{Option Price at VWAP?}
    J -- Price Extended Above VWAP --> K[Wait for Pullback to VWAP]
    K --> J
    J -- At or near VWAP --> L[Enter Trade]
    L --> M[Set Stop-Loss at or below Option Day's Low]
    M --> N[Target 10-15 Points / 1:1.5 to 1:2 RR]
```

---

## 2. Market Microstructure & Theoretical Foundations

### A. Intraday vs. Overnight Swings
- **Overnight Risk**: In swing option buying, overnight theta decay and gap risk heavily erode capital. Even if the macro directional call is correct, a multi-day consolidation crushes premium value.
- **Intraday Edge**: Intra-day trades suffer negligible theta bleed if entered properly, have zero overnight gap risk, require small capital allocations (e.g., ₹5,000–₹6,000 per lot), and deliver superior Return on Capital (ROC). In testing, the same data setup achieved a ~50–55% win rate in swing trades vs. ~70% in pure intraday execution.

### B. The Zero-Sum Nature of Derivatives
- Unlike the cash equity market—where collective wealth expands with economic growth, corporate earnings, and expanding market capitalization—the Futures & Options (F&O) market is an absolute **zero-sum game**.
- For every rupee gained by an option buyer, an equal rupee is paid by an option seller (less statutory taxes, exchange fees, and STT).
- Option sellers (institutions, high-net-worth desks, proprietary algorithmic desks) trade with heavy margin backing, seeking theta collection. Option buyers can win consistently only when they align with the directional pressure created by institutional sellers being trapped or accumulating heavily.

### C. Exchange Data Mechanics: The 3-Minute OI Engine
- A common misconception among retail traders is that proprietary institutions have millisecond-level tick data for Open Interest while retail is severely delayed.
- **The Reality**: The National Stock Exchange of India (NSE) broadcasts updated Open Interest (OI) snapshots only on a **3-minute cycle** across the entire market (retail, DII, FII, and proprietary desks alike).
- **Exchange Accounting Rule**: The exchange requires a position to remain active and un-squared for at least 3 minutes before classifying it as Open Interest. Any position entered and closed within that 3-minute window is logged merely as turnover/volume, not OI. Consequently, retail traders watching 3-minute OI delta operate on complete parity with institutional market participants.

---

## 3. The Rules-Based Intraday Strategy

### Rule 1: The Observation Window (09:15 AM – 11:00 AM)
- **Do NOT execute trades before 11:00 AM.**
- Between 09:15 AM and 10:30 AM, overnight positions are squared off, early morning margin adjustments occur, and institutional order books build initial inventory.
- Executing early on meager OI volume (e.g., 50,000–100,000 contracts) exposes traders to erratic false breakouts.
- By 11:00 AM, market participants have laid substantial open contracts across strikes, providing a reliable, statistically meaningful sample size.

### Rule 2: Directional Bias via Intraday PCR (Change in OI)
- Traditional PCR uses cumulative Total Open Interest (Total Put OI / Total Call OI), which contains historical, multi-week overhang.
- **The Murarka Formulation**: Focus specifically on **Intraday Change in OI**:
  $$\text{Intraday PCR} = \frac{\sum \Delta \text{Put Open Interest (Active Strikes)}}{\sum \Delta \text{Call Open Interest (Active Strikes)}}$$
- **Interpretation Matrix**:
  - **$\text{PCR} < 0.75$ (Bearish Imbalance)**: Call writers substantially outnumber Put writers. Strong institutional resistance overhead. **Action: Buy PUTs exclusively.**
  - **$\text{PCR} > 1.25$ (Bullish Imbalance)**: Put writers aggressively outnumber Call writers. Strong floor/support created below spot. **Action: Buy CALLs exclusively.**
  - **$0.80 \le \text{PCR} \le 1.20$ (Equilibrium)**: Equal tug-of-war between call and put writers; high chop risk. **Action: No trade.**

### Rule 3: Entry Execution Exclusively at VWAP
- **Concept of Fair Value**: The Volume-Weighted Average Price (VWAP) represents the benchmark average transaction price where institutional block orders were filled throughout the day.
- **Why Chasing Fails**: Because options carry finite expiry durations and extrinsic time value, buying an option that has spiked 20–30% above its VWAP forces the trader to pay a significant unearned premium. If the underlying asset pulls back even slightly, theta and gamma reversion inflict rapid drawdowns, triggering panic exits.
- **Execution Protocol**:
  - Plot VWAP directly on the option contract’s intraday chart (supported on TradingView, Reuters/LSEG, and broker terminals).
  - Wait patiently for the option premium to retrace to the VWAP line.
  - Enter long on confirmation of price respecting the VWAP line.
  - A typical trading session offers 2 to 3 distinct pullbacks to VWAP.

---

## 4. Strike Selection & Option Greek Optimization

| Greek / Attribute | Target Specification | Rationale & Practical Application |
| :--- | :--- | :--- |
| **Target Premium** | **₹60 to ₹100** | Small capital requirement per lot (~₹5,000–₹6,000 in Nifty); high percentage return on small point moves; strictly capped risk. |
| **Delta ($\Delta$)** | **0.30 to 0.38** | Slightly Out-of-the-Money (OTM) or At-The-Money (ATM). Delivers healthy point participation per underlying index move. |
| **Gamma ($\Gamma$)** | **Maximum / High** | Gamma peaks near ATM / near-OTM strikes. When an intraday directional push occurs, high gamma rapidly expands delta, creating outsized price expansion. |
| **Theta ($\Theta$)** | **Controlled vs. Delta** | By selecting delta around 0.35 and entering at VWAP, an underlying 50-point index move yields ~15–18 option points, comfortably outstripping intraday theta decay. |

---

## 5. Risk Management, Targets, and Gap-Day Protocols

### A. Stop-Loss & Position Sizing
- **Stop-Loss Location**: Set stop-loss strictly at or slightly below the **Day's Low (LOD)** of the option contract.
- **Why Day Low?**: Institutional algorithmic sweeps intentionally probe stop clusters placed just below technical candle lows. Setting the SL near the contract’s Day Low buffers the position from chop while maintaining a compact point risk (typically 10–15 points when entering near VWAP).
- **Position Sizing**: Limit allocation to 1–2 lots per initial trial. Because capital outlay is minimal (~₹6,000 per lot), a 10-point stop represents ~₹750 risk per lot.

### B. Profit Targets & Frequency
- **Target Expectation**: 10 to 15 points per trade.
- **Compound Efficiency**:
  - Two successful 15-point trades yield 30 points (~₹2,250 on a 75-lot contract).
  - Relative to a ₹6,000 capital base, 30 points represents an extraordinary daily return (~35–50% on employed capital).
  - Chasing unrealistic 50-to-100-point multibaggers in intraday options is the primary driver of giving back open profits.

### C. The Gap-Day Protocol (Large Gap Up / Down > 150–300 Points)
When the index opens with an extreme gap:
1. **No Trading Before 01:00 PM / 02:00 PM**: Morning sessions on gap days are dominated by forced squaring off of overnight short positions and severe Implied Volatility (IV) crush.
2. **Reset Base to 10:00 AM**: Discard the 09:15 AM opening price. Use the 10:00 AM price level as the new reference base for calculating intraday open interest accumulation.
3. **Exploit the European Session**: After 01:30 PM (European market open) and through the final closing hour (02:00 PM – 03:15 PM), IV has fully stabilized and actual directional institutional closing flows take over with exceptional clarity.

---

## 6. Advanced Inter-Market Analysis & Confluence

### Nifty Index Drivers & Heavyweight Confluence
Retail traders often analyze Nifty in isolation without understanding its index constituents. CA Nitin Murarka highlights two dominant pillars:
- **Financial Services / Bank Nifty**: Holds an approximate **~37% weighting** in Nifty 50.
- **Reliance Industries**: Holds an approximate **~10% weighting** in Nifty 50.
- **Combined Weight**: These two drivers account for **nearly 50%** of the entire Nifty index.
- **Confluence Rule**: For highest probability setups in Nifty options, cross-check Bank Nifty PCR and Reliance PCR. When Bank Nifty PCR and Nifty PCR exhibit simultaneous directional imbalances, the probability of a decisive trend approaches its peak.

### Bank Nifty vs. Sensex Expiry Behavior
- While Bank Nifty historically offered the premier volatility for option buyers, the emergence of **BSE Sensex weekly contracts** has introduced high institutional liquidity, massive contract volumes, and tight bid-ask spreads.
- On expiry sessions, Sensex options frequently offer cleaner trend continuity and reduced bid-ask slippage compared to fragmented mid-week contracts.

---

## 7. Operational Playbook Checklist

Before initiating any intraday option buying trade, verify the following checklist:

| # | Parameter | Required Condition | Status Check |
| :--- | :--- | :--- | :--- |
| 1 | **Time Check** | Is the current market time after 11:00 AM IST (or after 01:30 PM on gap days)? | [ ] Pass |
| 2 | **Data Sample Size** | Has sufficient open interest built across near strikes (> 1.5–2 hours of trading)? | [ ] Pass |
| 3 | **Intraday PCR** | Is Put Change in OI / Call Change in OI either **< 0.75** (Put buy) or **> 1.25** (Call buy)? | [ ] Pass |
| 4 | **Strike Selection** | Is the strike premium between ₹60 and ₹100 with Delta in the 0.30–0.38 range? | [ ] Pass |
| 5 | **Price vs. VWAP** | Is the option premium currently trading directly at or bouncing off the contract's VWAP line? | [ ] Pass |
| 6 | **Stop-Loss** | Is the stop-loss clearly anchored at or beneath the Day's Low of the contract? | [ ] Pass |
| 7 | **Target Discipline** | Is the profit target set realistically between 10 and 15 points (1:1.5+ RR)? | [ ] Pass |

---

# Related Concepts

* [Equities Asset Class](/asset-classes/equities.md) - Overview of common and preferred equity instruments, ownership rights, and valuation dynamics.
* [Equity Markets & Microstructure](/markets/equity-markets.md) - Continuous trading venues, order books, liquidity providers, and exchange mechanics.
* [Black-Scholes Option Pricing Framework](/valuations/black-scholes-model.md) - Analytical European option pricing model and Greek sensitivity analysis.
* [Implied Volatility (IV)](/metrics/implied-volatility.md) - Market uncertainty metric and IV crush management during gap openings.
* [Quantitative Finance Foundations](/playbooks/quantitative-finance-intro.md) - Quantitative portfolio modeling, pair trading, and statistical arbitrage.
* [Risk Management & Position Sizing](/playbooks/risk-management.md) - Quantitative standards for position limit control, drawdown mitigation, and portfolio risk management.
* [Sharpe Ratio](/metrics/sharpe-ratio.md) - Risk-adjusted return metric evaluating portfolio and trading strategy performance.
* [OKF Taxonomy Specification](/references/taxonomy.md) - Canonical taxonomy specification defining concept types and rules.
