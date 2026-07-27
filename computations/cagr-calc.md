---
type: Attested Computation
title: CAGR Calculation
description: Sanctioned computation formula to calculate the Compound Annual Growth Rate over a time period.
tags: [computation, cagr, metrics, math]
status: stable
stale_after: 2027-07-27
runtime: python
parameters:
  - { name: beginning_value, type: float, required: true }
  - { name: ending_value, type: float, required: true }
  - { name: years, type: float, required: true }
executor:
  resource: references/skills/run-python-calc.md
  receipt: [execution_id, parameters, result]
attester:
  resource: references/attesters/cagr_attester.py
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:lead-analyst, at: 2026-07-27T00:00:00Z }
sources:
  - id: cagr-math
    resource: https://www.investopedia.com/terms/c/cagr.asp
    title: Standard CAGR Mathematical Formulation
---

# Computation

```python
def compute_cagr(beginning_value: float, ending_value: float, years: float) -> float:
    if beginning_value <= 0:
        raise ValueError("beginning_value must be greater than 0")
    if years <= 0:
        raise ValueError("years must be greater than 0")
    return (ending_value / beginning_value) ** (1.0 / years) - 1.0
```

This computation binds `beginning_value`, `ending_value`, and `years` per the standard formula.[^cagr-math]

[^cagr-math]: Standard CAGR Mathematical Formulation
