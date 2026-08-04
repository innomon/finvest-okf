---
type: Metric
title: Equity Risk Premium (ERP)
description: Measure of excess return required over risk-free rate, introducing Damodaran implied ERP and Country Risk Premium (CRP).
tags: [metric, erp, crp, cost-of-capital, wacc, damodaran]
status: stable
stale_after: 2027-08-03
sources:
  - id: damodaran-erp
    resource: https://pages.stern.nyu.edu/~adamodar/pdfol/papers/ERP2025.pdf
    title: Aswath Damodaran Implied Equity Risk Premium Paper
    author: human:aswath-damodaran
generated: { by: human:finvest-ingest, at: 2026-08-03T09:04:20.871262+05:30 }
---

# Equity Risk Premium (ERP)

The Equity Risk Premium (ERP) represents the extra return required by investors to compensate them for holding equities over a risk-free asset ($R_f$). It serves as a core input in determining the Cost of Equity ($r_e$) and Weighted Average Cost of Capital ($WACC$).

# Damodaran Implied ERP Methodology

Rather than relying purely on historical backward-looking risk premiums, Aswath Damodaran pioneered the **Implied Equity Risk Premium** method:

1. **Current Market Index Pricing**: Take the current level of an equity index (e.g., S&P 500).
2. **Expected Cash Distributions**: Forecast total cash returns to equity (dividends + net share buybacks) for explicit forecast years ($t=1 \dots 5$).
3. **Solving for Internal Rate of Return**: Solve for the internal discount rate ($r$) that equates present value of cash flows plus terminal index value to current index level ($\text{Index}_0$):
   $$\text{Index}_0 = \sum_{t=1}^N \frac{\text{Cash Payoff}_t}{(1 + r)^t} + \frac{\text{Terminal Index Value}}{(1 + r)^N}$$
4. **Implied ERP Calculation**:
   $$\text{Implied ERP} = r - R_f$$

# Country Risk Premium (CRP)

For multinational companies or emerging market investments, Damodaran expands the ERP using Country Risk Premiums based on sovereign default spreads:
$$\text{Total ERP}_{\text{country}} = \text{Mature Market ERP} + \text{CRP}$$
$$\text{CRP} = \text{Sovereign Default Spread} \times \left( \frac{\sigma_{\text{equity}}}{\sigma_{\text{sovereign bond}}} \right)$$

# Related Concepts

* [Aswath Damodaran Valuation Master Playbook](/playbooks/damodaran-valuation-playbook.md) - Master valuation framework synthesizing DCF, narrative-to-numbers, growth estimation, relative multiples, implied ERP, and real options.

* [Weighted Average Cost of Capital (WACC)](/valuations/wacc.md)
* [Discounted Cash Flow (DCF)](/valuations/dcf-valuation.md)
* [Bond Markets](/markets/bond-markets.md)
