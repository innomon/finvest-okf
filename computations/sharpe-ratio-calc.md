---
type: Attested Computation
title: Sharpe Ratio Calculation
description: Sanctioned computation formula to calculate the Sharpe Ratio of risk-adjusted excess returns.
tags: [computation, sharpe-ratio, risk, volatility]
status: stable
stale_after: 2027-07-27
runtime: python
parameters:
  - { name: portfolio_return, type: float, required: true }
  - { name: risk_free_rate, type: float, required: true }
  - { name: portfolio_stdev, type: float, required: true }
executor:
  resource: references/skills/run-python-calc.md
  receipt: [execution_id, parameters, result]
attester:
  resource: references/attesters/sharpe_attester.py
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:lead-analyst, at: 2026-07-27T00:00:00Z }
sources:
  - id: sharpe-math
    resource: https://www.jstor.org/stable/2351320
    title: Standard Sharpe Ratio Formulation
---

# Computation

```python
def compute_sharpe_ratio(
    portfolio_return: float,
    risk_free_rate: float,
    portfolio_stdev: float
) -> float:
    if portfolio_stdev <= 0:
        raise ValueError("portfolio_stdev must be greater than 0")
    return (portfolio_return - risk_free_rate) / portfolio_stdev
```

Computes Sharpe ratio given portfolio return, risk-free rate, and standard deviation.[^sharpe-math]

[^sharpe-math]: Standard Sharpe Ratio Formulation
