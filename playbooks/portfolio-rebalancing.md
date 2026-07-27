---
type: Playbook
title: Portfolio Rebalancing Framework
description: Systematic process for realigning portfolio asset weights to target risk-return parameters.
tags: [playbook, portfolio-rebalancing, asset-allocation, risk-control]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: vanguard-rebalancing
    resource: https://corporate.vanguard.com/content/dam/corp/research/pdf/best-practices-for-portfolio-rebalancing.pdf
    title: Vanguard Research - Best Practices for Portfolio Rebalancing
    author: team:vanguard-research
    last_modified: 2025-12-10
    usage_count: 21000
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Overview

Over time, asset classes experience divergent returns, causing portfolio weights to drift from target allocations.[^vanguard-rebalancing] Systematic rebalancing restores desired risk parameters.

# Execution Triggers

1. **Calendar Rebalancing**: Rebalancing on fixed recurring dates (e.g. semi-annually or annually).
2. **Tolerance Band Rebalancing**: Rebalancing triggered whenever an asset allocation drifts by more than a set threshold (e.g. $\pm 5\%$) from target weight.

# Procedure

1. Calculate current market value and weight per asset class ([Equities](/asset-classes/equities.md), [Fixed Income](/asset-classes/fixed-income.md), [Real Estate](/asset-classes/real-estate.md)).
2. Identify asset classes exceeding target ceiling.
3. Sell overweight positions and allocate proceeds to underweight positions to minimize tax friction.

[^vanguard-rebalancing]: Vanguard Research - Best Practices for Portfolio Rebalancing
