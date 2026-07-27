---
type: Metric
title: Compound Annual Growth Rate (CAGR)
description: Geometric mean growth rate of an investment assuming profits are reinvested over multiple periods.
tags: [metrics, growth, return, cagr, geometric-mean]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:lead-analyst, at: 2026-07-27T00:00:00Z }
sources:
  - id: investopedia-cagr
    resource: https://www.investopedia.com/terms/c/cagr.asp
    title: Investopedia CAGR Definition & Formula
    author: team:investopedia-fin
    last_modified: 2026-03-01
    usage_count: 18500
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Definition

The Compound Annual Growth Rate (CAGR) measures the constant rate of return required for an investment to grow from its beginning balance to its ending balance over a specified number of years.[^investopedia-cagr]

# Formula

$$\text{CAGR} = \left( \frac{\text{Ending Value}}{\text{Beginning Value}} \right)^{\frac{1}{n}} - 1$$

Where:
* $\text{Ending Value}$ = Final investment valuation.
* $\text{Beginning Value}$ = Initial investment valuation.
* $n$ = Number of years (or fractional years).

# Attested Computation

The sanctioned calculation for CAGR is executed via the [CAGR Attested Computation](/computations/cagr-calc.md).

[^investopedia-cagr]: Investopedia CAGR Definition & Formula
