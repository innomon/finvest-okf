---
type: Attested Computation
title: Synthetic Credit Rating & Default Spread Computation
description: Attested calculation mapping firm interest coverage ratios to Damodaran synthetic credit ratings and default spreads.
tags: [computation, synthetic-rating, cost-of-debt, interest-coverage, damodaran]
status: stable
stale_after: 2027-08-03
runtime: python
executor: { resource: references/skills/run-python-calc.md, receipt: ['execution_id', 'parameters', 'result'] }
attester: { resource: references/attesters/synthetic_rating_attester.py }
sources:
  - id: damodaran-ratings
    resource: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html
    title: Damodaran Ratings and Default Spreads Data
    author: human:aswath-damodaran
generated: { by: human:finvest-ingest, at: 2026-08-03T09:04:20.882556+05:30 }
---

# Computation

```python
def compute_synthetic_rating(interest_coverage_ratio: float) -> dict:
    if interest_coverage_ratio > 8.5:
        return {"rating": "AAA", "default_spread": 0.0069}
    elif interest_coverage_ratio > 6.5:
        return {"rating": "AA", "default_spread": 0.0085}
    elif interest_coverage_ratio > 5.5:
        return {"rating": "A+", "default_spread": 0.0110}
    elif interest_coverage_ratio > 4.25:
        return {"rating": "A", "default_spread": 0.0125}
    elif interest_coverage_ratio > 3.0:
        return {"rating": "BBB", "default_spread": 0.0175}
    elif interest_coverage_ratio > 2.0:
        return {"rating": "BB", "default_spread": 0.0250}
    elif interest_coverage_ratio > 1.5:
        return {"rating": "B+", "default_spread": 0.0325}
    elif interest_coverage_ratio > 1.0:
        return {"rating": "B", "default_spread": 0.0400}
    else:
        return {"rating": "CCC/D", "default_spread": 0.0800}
```

Attested calculation mapping a firm's Interest Coverage Ratio ($\frac{EBIT}{\text{Interest Expense}}$) to Damodaran's synthetic credit rating lookup table and default spread over risk-free rate.[^damodaran-ratings]

[^damodaran-ratings]: Damodaran Credit Ratings and Default Spreads Lookup Data

# Related Concepts

* [Aswath Damodaran Valuation Master Playbook](/playbooks/damodaran-valuation-playbook.md) - Master valuation framework synthesizing DCF, narrative-to-numbers, growth estimation, relative multiples, implied ERP, and real options.
