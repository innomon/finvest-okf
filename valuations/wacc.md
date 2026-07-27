---
type: Valuation Framework
title: Weighted Average Cost of Capital (WACC)
description: Average after-tax cost of a firm's capital components weighted by market value proportions.
tags: [valuation, wacc, cost-of-capital, capm, discount-rate]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: cfa-wacc-reading
    resource: https://www.cfainstitute.org/en/membership/professional-development/refresher-readings/cost-capital-foundational-concepts
    title: CFA Institute Cost of Capital Foundational Concepts
    author: team:cfa-curriculum
    last_modified: 2026-02-15
    usage_count: 22100
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Definition

Weighted Average Cost of Capital (WACC) represents the required rate of return an enterprise must earn on its existing asset base to satisfy its equity holders and debt creditors.[^cfa-wacc-reading]

# Formula

$$\text{WACC} = \left( \frac{E}{V} \times R_e \right) + \left( \frac{D}{V} \times R_d \times (1 - T_c) \right)$$

Where:
* $E$ = Market value of firm's equity.
* $D$ = Market value of firm's debt.
* $V = E + D$ = Total market value of enterprise capital.
* $R_e$ = Cost of equity (derived via CAPM: $R_e = R_f + \beta \times \text{ERP}$).
* $R_d$ = Pre-tax cost of debt.
* $T_c$ = Corporate tax rate.

# Attested Computation

Execute exact WACC calculations via the [WACC Attested Computation](/computations/wacc-calc.md).

[^cfa-wacc-reading]: CFA Institute Cost of Capital Foundational Concepts
