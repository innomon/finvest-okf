---
type: Market Structure
title: Equity Markets
description: Overview of primary and secondary stock exchange operations, continuous trading mechanisms, and order book dynamics.
tags: [markets, equity-markets, stock-exchanges, liquidity, order-book]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:lead-analyst, at: 2026-07-27T00:00:00Z }
sources:
  - id: nyse-trading-guide
    resource: https://www.nyse.com/market-model
    title: NYSE Market Model & Order Execution Manual
    author: team:nyse-market-operations
    last_modified: 2026-01-20
    usage_count: 11200
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Overview

Equity markets facilitate the issuance and trading of corporate shares.[^nyse-trading-guide]

# Market Segments

1. **Primary Market**: Initial Public Offerings (IPOs) and follow-on equity offerings where corporations raise capital directly from institutional buyers.
2. **Secondary Market**: Continuous trading venues (NYSE, Nasdaq, LSE) where existing equity shares are exchanged between investors.

# Trading Mechanics

* **Continuous Limit Order Book**: Matching engine matching buy bids and sell asks according to price-time priority.
* **Market Makers**: Institutional liquidity providers maintaining two-sided quotes to narrow bid-ask spreads.

[^nyse-trading-guide]: NYSE Market Model & Order Execution Manual

# Related Concepts

* [Equities Asset Class](/asset-classes/equities.md) - Common and preferred stock instruments, residual claims, and equity characteristics.
* [Rules-Based Intraday Options Strategy](/playbooks/upserge-option-trading.md) - Intraday options buying framework leveraging NSE 3-minute Open Interest dynamics and VWAP fair value execution.
