---
type: Valuation Framework
title: Discounted Cash Flow (DCF) Valuation
description: Intrinsic valuation model estimating present value of projected future free cash flows discounted at WACC.
tags: [valuation, dcf, intrinsic-value, fcf, wacc]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: damodaran-dcf
    resource: https://pages.stern.nyu.edu/~adamodar/pdfol/valed2/ch11.pdf
    title: Aswath Damodaran Discounted Cash Flow Valuation Guide
    author: human:aswath-damodaran
    last_modified: 2026-01-15
    usage_count: 31000
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Overview

Discounted Cash Flow (DCF) valuation posits that the intrinsic value of an asset equals the sum of its expected future cash flows, discounted back to the present using an appropriate risk-adjusted discount rate.[^damodaran-dcf]

# Core Formula

$$\text{Enterprise Value} = \sum_{t=1}^{N} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{Terminal Value}}{(1 + \text{WACC})^N}$$

Where:
* $\text{FCFF}_t$ = Free Cash Flow to Firm in year $t$.
* $\text{WACC}$ = [Weighted Average Cost of Capital](/valuations/wacc.md).
* $\text{Terminal Value}$ = Estimated value beyond explicit projection period $N$, calculated using Perpetual Growth Model:
  $$\text{Terminal Value} = \frac{\text{FCFF}_{N+1}}{\text{WACC} - g}$$

# Attested Computation

Execute exact multi-period DCF valuations using the [DCF Attested Computation](/computations/dcf-calc.md).

[^damodaran-dcf]: Aswath Damodaran Discounted Cash Flow Valuation Guide

# Related Concepts

* [Aswath Damodaran Valuation Master Playbook](/playbooks/damodaran-valuation-playbook.md) - Master valuation framework synthesizing DCF, narrative-to-numbers, growth estimation, relative multiples, implied ERP, and real options.
