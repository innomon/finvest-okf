---
type: Playbook
title: Risk Management & Position Sizing
description: Quantitative standards for position limit control, drawdown mitigation, and portfolio risk management.
tags: [playbook, risk-management, position-sizing, var, stop-loss]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: garp-frm
    resource: https://www.garp.org/frm
    title: GARP Financial Risk Manager (FRM) Handbook
    author: team:garp-research
    last_modified: 2026-01-05
    usage_count: 19000
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Overview

Effective investment management requires strict risk controls to protect capital against tail risk and catastrophic portfolio drawdowns.[^garp-frm]

# Position Sizing Rules

* **Single Issuer Limit**: Maximum 5% of total portfolio capital allocated to any single equity position.
* **Sector Concentration Limit**: Maximum 20% total allocation to any single industry sector.
* **Asset Class Limits**: Portfolio bounds set by mandate risk profile (e.g. 60% Equity / 40% Fixed Income).

# Risk Metrics & Protocols

1. **Value at Risk (VaR)**: Estimate maximum loss over a 10-day period at a 95% confidence level.
2. **Sharpe Ratio Monitoring**: Track portfolio risk-adjusted returns using [Sharpe Ratio](/metrics/sharpe-ratio.md).
3. **Hard Stop-Loss Rules**: Mandatory position review upon 15% drawdown from cost basis.

[^garp-frm]: GARP Financial Risk Manager (FRM) Handbook

# Related Concepts

* [James H. Simons: Quantitative Investment & Model Infrastructure](/playbooks/math2money.md) - Master interview transcript, executive summary, and key takeaways from James Simons.
* [Rules-Based Intraday Options Strategy](/playbooks/upserge-option-trading.md) - Systematic intraday options buying framework by CA Nitin Murarka using PCR, VWAP, and Day Low stop losses.
