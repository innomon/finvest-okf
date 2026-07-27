---
type: Attested Computation
title: Multi-Period DCF Enterprise Valuation
description: Sanctioned multi-period Discounted Cash Flow (DCF) enterprise valuation computation with perpetual growth terminal value.
tags: [computation, dcf, valuation, enterprise-value]
status: stable
stale_after: 2027-07-27
runtime: python
parameters:
  - { name: cash_flows, type: array, required: true }
  - { name: discount_rate, type: float, required: true }
  - { name: terminal_growth_rate, type: float, required: true }
executor:
  resource: references/skills/run-python-calc.md
  receipt: [execution_id, parameters, result]
attester:
  resource: references/attesters/dcf_attester.py
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: dcf-math
    resource: https://pages.stern.nyu.edu/~adamodar/pdfol/valed2/ch11.pdf
    title: Damodaran Multi-Stage DCF Model
---

# Computation

```python
def compute_dcf_valuation(
    cash_flows: list[float],
    discount_rate: float,
    terminal_growth_rate: float
) -> float:
    if discount_rate <= terminal_growth_rate:
        raise ValueError("discount_rate must be strictly greater than terminal_growth_rate")
    pv_cash_flows = sum(cf / ((1.0 + discount_rate) ** (t + 1)) for t, cf in enumerate(cash_flows))
    terminal_cf = cash_flows[-1] * (1.0 + terminal_growth_rate)
    terminal_value = terminal_cf / (discount_rate - terminal_growth_rate)
    pv_terminal_value = terminal_value / ((1.0 + discount_rate) ** len(cash_flows))
    return pv_cash_flows + pv_terminal_value
```

Multi-period DCF valuation combining explicitly projected cash flows and Gordon Growth terminal value.[^dcf-math]

[^dcf-math]: Damodaran Multi-Stage DCF Model
