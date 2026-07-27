---
type: Attested Computation
title: WACC Calculation
description: Sanctioned computation formula to calculate the Weighted Average Cost of Capital.
tags: [computation, wacc, valuation, cost-of-capital]
status: stable
stale_after: 2027-07-27
runtime: python
parameters:
  - { name: equity_value, type: float, required: true }
  - { name: debt_value, type: float, required: true }
  - { name: cost_of_equity, type: float, required: true }
  - { name: cost_of_debt, type: float, required: true }
  - { name: tax_rate, type: float, required: true }
executor:
  resource: references/skills/run-python-calc.md
  receipt: [execution_id, parameters, result]
attester:
  resource: references/attesters/wacc_attester.py
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: wacc-math
    resource: https://www.cfainstitute.org/en/membership/professional-development/refresher-readings/cost-capital-foundational-concepts
    title: Standard WACC Formulation
---

# Computation

```python
def compute_wacc(
    equity_value: float,
    debt_value: float,
    cost_of_equity: float,
    cost_of_debt: float,
    tax_rate: float
) -> float:
    total_capital = equity_value + debt_value
    if total_capital <= 0:
        raise ValueError("Total capital (equity + debt) must be greater than 0")
    weight_equity = equity_value / total_capital
    weight_debt = debt_value / total_capital
    after_tax_cost_of_debt = cost_of_debt * (1.0 - tax_rate)
    return (weight_equity * cost_of_equity) + (weight_debt * after_tax_cost_of_debt)
```

Sanctioned WACC formula binding equity/debt market weights and tax shields.[^wacc-math]

[^wacc-math]: Standard WACC Formulation
