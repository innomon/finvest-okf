---
type: Valuation Framework
title: Real Options Valuation Framework
description: Valuation framework applying Black-Scholes option pricing to corporate real options, patents, undeveloped reserves, and distressed equity.
tags: [valuation, real-options, black-scholes, patents, distressed-equity, damodaran]
status: stable
stale_after: 2027-08-03
sources:
  - id: damodaran-real-options
    resource: https://pages.stern.nyu.edu/~adamodar/pdfol/valed2/ch28.pdf
    title: Aswath Damodaran Real Options Valuation
    author: human:aswath-damodaran
generated: { by: human:finvest-ingest, at: 2026-08-03T09:04:20.868015+05:30 }
---

# Real Options Valuation Framework

Real Options Valuation applies option pricing theory (Black-Scholes and Binomial Option Pricing models) to value real assets and strategic business opportunities that possess flexibility, delay rights, expansion options, or abandonment choices.

# Damodaran Real Option Applications

1. **Patents & Undeveloped Reserves as Call Options**:
   * **Underlying Asset ($S$)**: Present value of cash flows from commercializing the patent or extracting the reserve.
   * **Strike Price ($K$)**: Capital expenditure required to develop the asset or build production facilities.
   * **Expiration ($t$)**: Patent lifespan or lease duration.
   * **Variance ($\sigma^2$)**: Variance in the value of underlying cash flows.

2. **Distressed Equity as a Call Option on Firm Assets**:
   * In highly levered firms near bankruptcy, equity behaves like a European call option on the firm's total assets, where:
   * **Underlying Asset ($S$)**: Total Enterprise Value of the firm's assets.
   * **Strike Price ($K$)**: Face value of outstanding debt liabilities.
   * **Expiration ($t$)**: Average maturity of the debt.
   * *Insight*: When asset value falls below debt face value, equity value does not fall to zero; it retains option value driven by volatility ($\sigma$).

3. **Option to Expand / Delay / Abandon**:
   * Valuing staged R&D investments, multi-phase infrastructure projects, or exit flexibilities during downturns.

# Related Concepts

* [Aswath Damodaran Valuation Master Playbook](/playbooks/damodaran-valuation-playbook.md) - Master valuation framework synthesizing DCF, narrative-to-numbers, growth estimation, relative multiples, implied ERP, and real options.

* [Discounted Cash Flow (DCF)](/valuations/dcf-valuation.md)
* [Weighted Average Cost of Capital (WACC)](/valuations/wacc.md)
* [Black-Scholes Option Pricing Framework](/valuations/black-scholes-model.md) - Foundational European option pricing methodology applied to corporate real options.
* [Implied Volatility (IV)](/metrics/implied-volatility.md) - Risk metric capturing uncertainty for option valuation.
* [Risk Management & Position Sizing](/playbooks/risk-management.md)
