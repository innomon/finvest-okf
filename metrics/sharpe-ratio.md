---
type: Metric
title: Sharpe Ratio
description: Measure of risk-adjusted excess return per unit of total portfolio volatility.
tags: [metrics, sharpe-ratio, risk-adjusted-return, portfolio, volatility]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:lead-analyst, at: 2026-07-27T00:00:00Z }
sources:
  - id: sharpe-1966
    resource: https://www.jstor.org/stable/2351320
    title: William F. Sharpe (1966) - Mutual Fund Performance
    author: human:william-sharpe
    last_modified: 2024-01-01
    usage_count: 32000
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Definition

Developed by Nobel laureate William F. Sharpe, the Sharpe Ratio quantifies the reward per unit of risk taken.[^sharpe-1966] It measures how well the return of an asset compensates the investor for the risk taken relative to a risk-free benchmark.

# Formula

$$\text{Sharpe Ratio} = \frac{R_p - R_f}{\sigma_p}$$

Where:
* $R_p$ = Expected portfolio return.
* $R_f$ = Risk-free rate (e.g. 10-year US Treasury yield).
* $\sigma_p$ = Standard deviation of portfolio excess returns.

# Interpretation

* $< 1.0$: Sub-optimal risk-adjusted return.
* $1.0 - 1.99$: Good risk-adjusted return.
* $\ge 2.0$: Excellent risk-adjusted performance.

# Attested Computation

Refer to the [Sharpe Ratio Attested Computation](/computations/sharpe-ratio-calc.md).

# Related Concepts

* [Quantitative Finance: Foundations & Portfolio Optimization](/playbooks/quantitative-finance-intro.md) - Mean-variance portfolio construction and objective functions.
* [Risk Management & Position Sizing](/playbooks/risk-management.md) - Stop-loss rules and drawdown management.
* [Rules-Based Intraday Options Strategy](/playbooks/upserge-option-trading.md) - Data-driven intraday options buying framework.

[^sharpe-1966]: William F. Sharpe (1966) - Mutual Fund Performance
