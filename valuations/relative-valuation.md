---
type: Valuation Framework
title: Relative Valuation Framework
description: Valuation methodology comparing asset pricing using market multiples (P/E, EV/EBITDA, EV/Sales) adjusted for growth and risk.
tags: [valuation, relative-valuation, pe-ratio, ev-ebitda, damodaran]
status: stable
stale_after: 2027-08-03
sources:
  - id: damodaran-relative
    resource: https://pages.stern.nyu.edu/~adamodar/pdfol/valed2/ch18.pdf
    title: Aswath Damodaran Relative Valuation Framework
    author: human:aswath-damodaran
generated: { by: human:finvest-ingest, at: 2026-08-03T09:04:20.860778+05:30 }
---

# Relative Valuation Framework

Relative valuation estimates the value of an asset by comparing it to the market pricing of similar ("comparable") assets using valuation multiples scaled by a common financial metric (such as Earnings, Revenues, Book Value, or Operating Cash Flow).

# Core Principles (Damodaran Framework)

1. **Standardization**: Market prices are converted into standardized multiples to allow cross-company comparison:
   * **Earnings Multiples**: Price-to-Earnings ($P/E$), Enterprise Value to EBITDA ($EV/EBITDA$), $EV/EBIT$.
   * **Book Value Multiples**: Price-to-Book ($P/B$), $EV/BV$.
   * **Revenue Multiples**: Enterprise Value to Sales ($EV/Sales$), Price-to-Sales ($P/S$).

2. **The Three Fundamentals**: Every multiple is driven by three fundamental drivers derived from DCF:
   $$\frac{P_0}{E_1} = \frac{\text{Payout Ratio} \cdot (1 + g)}{r - g}$$
   $$\frac{EV}{EBITDA} = \frac{(1 - t) \cdot (1 - \text{Reinvestment Rate}) + \frac{\text{Depr}(t)}{\text{EBITDA}}}{WACC - g}$$
   * **Growth ($g$)**: Higher expected fundamental growth increases multiples.
   * **Risk ($r$ or $WACC$)**: Higher cost of capital reduces multiples.
   * **Reinvestment / Cash Flow Generation**: Higher reinvestment needs reduce cash flow payout, adjusting the sustainable multiple.

3. **Controlling for Differences (Damodaran PEG & Regression)**:
   * Comparing simple peer averages without controlling for growth leads to mispricing errors.
   * **PEG Ratio**: $\text{PEG} = \frac{P/E}{g_{\text{expected}}}$ controls for short-term growth rate differentials.
   * **Cross-Sectional Regressions**: Regressing multiples against growth, risk, and payout ratios across sector peers to calculate predicted multiples.

# Related Concepts

* [Aswath Damodaran Valuation Master Playbook](/playbooks/damodaran-valuation-playbook.md) - Master valuation framework synthesizing DCF, narrative-to-numbers, growth estimation, relative multiples, implied ERP, and real options.

* [Discounted Cash Flow (DCF)](/valuations/dcf-valuation.md)
* [Price-to-Earnings Ratio (P/E)](/metrics/pe-ratio.md)
* [Comparable Company Analysis](/valuations/comparable-company-analysis.md)
