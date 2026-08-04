---
type: Metric
title: Reinvestment Rate & Fundamental Growth
description: Capital reinvestment metric linking EBIT(1-t) retention, ROIC, and fundamental organic growth rates.
tags: [metric, reinvestment-rate, growth, roic, fcf, damodaran]
status: stable
stale_after: 2027-08-03
sources:
  - id: damodaran-growth
    resource: https://pages.stern.nyu.edu/~adamodar/pdfol/valed2/ch11.pdf
    title: Aswath Damodaran Estimation of Growth Rates
    author: human:aswath-damodaran
generated: { by: human:finvest-ingest, at: 2026-08-03T09:04:20.875884+05:30 }
---

# Reinvestment Rate & Fundamental Growth

The Reinvestment Rate measures the percentage of operating earnings ($EBIT(1-t)$) or equity earnings ($\text{Net Income}$) that a firm retains and reinvests back into capital assets, research & development, and net working capital to generate future growth.

# Damodaran Fundamental Growth Equation

Damodaran establishes that fundamental growth ($g$) cannot be set arbitrarily; it is mathematically linked to capital efficiency and reinvestment:

$$\text{Reinvestment Rate} = \frac{\text{Net CapEx} + \Delta\text{Non-Cash Working Capital} + \text{R\&D CapEx}}{EBIT(1 - t)}$$

$$\text{Fundamental Operating Growth } (g) = \text{Return on Invested Capital (ROIC)} \times \text{Reinvestment Rate}$$

# Equity Reinvestment Rate

For Free Cash Flow to Equity (FCFE) models:

$$\text{Equity Reinvestment Rate} = \frac{\text{CapEx} - \text{Depr} + \Delta\text{WC} - (\text{New Debt Issued} - \text{Debt Repaid})}{\text{Net Income}}$$

$$\text{Fundamental Net Income Growth } (g_{\text{net}}) = \text{Return on Equity (ROE)} \times \text{Equity Reinvestment Rate}$$

# Key Insights

* A high growth rate ($g$) requires either a high reinvestment rate or high capital efficiency ($\text{ROIC}$).
* In terminal steady-state, $g \le R_f$, and the reinvestment rate must equal $\frac{g}{\text{ROIC}_{\text{terminal}}}$.

# Related Concepts

* [Aswath Damodaran Valuation Master Playbook](/playbooks/damodaran-valuation-playbook.md) - Master valuation framework synthesizing DCF, narrative-to-numbers, growth estimation, relative multiples, implied ERP, and real options.

* [Free Cash Flow (FCF)](/metrics/free-cash-flow.md)
* [Return on Invested Capital (ROIC)](/metrics/roic.md)
* [Discounted Cash Flow (DCF)](/valuations/dcf-valuation.md)
