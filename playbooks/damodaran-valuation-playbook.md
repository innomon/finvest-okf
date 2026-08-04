---
type: Playbook
title: Aswath Damodaran Valuation Master Playbook
description: Comprehensive valuation playbook unifying Damodaran's DCF methodology, narrative-to-numbers workflow, young growth valuation, relative valuation multiples, implied ERP, and real options.
tags: [playbook, damodaran, dcf, valuation-strategy, narrative-and-numbers, young-growth, erp, relative-valuation]
status: stable
stale_after: 2028-12-31
sources:
  - id: damodaran-dcf-guide
    resource: https://pages.stern.nyu.edu/~adamodar/pdfol/valed2/ch11.pdf
    title: Aswath Damodaran Discounted Cash Flow Valuation Guide
    author: human:aswath-damodaran
  - id: damodaran-narrative-book
    resource: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/narrative/narrativeandnumbers.html
    title: Narrative and Numbers: The Value of Stories in Business
    author: human:aswath-damodaran
generated: { by: "human:finvest-team", at: "2026-08-04T12:00:00Z" }
---

# Aswath Damodaran Valuation Master Playbook

This master playbook unifies the comprehensive valuation frameworks developed by Professor Aswath Damodaran (NYU Stern). It bridges qualitative corporate strategy, quantitative Discounted Cash Flow (DCF) modeling, relative valuation, credit risk estimation, and option pricing into an integrated analytical system.

---

## 1. The Core Philosophy: Narrative and Numbers

Every valuation is a bridge between a qualitative business narrative ("the story") and quantitative financial inputs ("the numbers").

```
[ Business Narrative ]  --->  [ Financial Inputs ]  --->  [ Intrinsic Value ]
 (Story & Strategy)           (Growth, Margins, WACC)       (DCF Valuation)
```

1. **Develop a Business Story**: Articulate the firm's TAM, competitive advantage (moat), margin trajectory, and capital intensity.
2. **Test Story Feasibility**: Check story assumptions against microeconomic realities, market size constraints, and competitor capabilities.
3. **Translate Story to Valuation Inputs**:
   * *High-growth disruptor*: Elevated initial revenue growth ($g$), high reinvestment, lower starting margins improving over time, higher initial $WACC$.
   * *Mature cash cow*: Stable low growth ($g \approx g_{\text{risk-free}}$), low reinvestment rate, high target operating margins, lower $WACC$.
4. **Stress-Test & Feedback Loop**: Update valuation models continuously as quarterly releases or macro shifts validate or alter the core narrative.

---

## 2. Intrinsic Valuation Engine (DCF Framework)

The intrinsic value of any firm equals the present value of its expected future cash flows, discounted at a risk-adjusted cost of capital.

$$\text{Enterprise Value} = \sum_{t=1}^{N} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{Terminal Value}}{(1 + \text{WACC})^N}$$

### Core Mechanics & Equations

* **Free Cash Flow to Firm (FCFF)**:
  $$\text{FCFF} = \text{EBIT} \times (1 - t) + \text{Depreciation \& Amortization} - \text{CapEx} - \Delta\text{Working Capital}$$
* **Fundamental Growth Equation**:
  $$\text{Fundamental Growth } (g) = \text{Reinvestment Rate} \times \text{ROIC}$$
  *Where $\text{Reinvestment Rate} = \frac{\text{Net CapEx} + \Delta\text{Working Capital}}{\text{EBIT}(1-t)}$.*
* **Implied Equity Risk Premium (ERP)**:
  Damodaran replaces backward-looking historical premiums with forward-looking **Implied ERP**, solving for the internal rate of return that equates current index price level to expected future dividends and buybacks.
  $$\text{Total ERP} = \text{Implied Base ERP} + \text{Country Risk Premium (CRP)}$$
* **Terminal Value & Perpetual Growth Constraint**:
  $$\text{Terminal Value} = \frac{\text{FCFF}_{N+1}}{\text{WACC} - g_n}$$
  *Constraint:* The terminal growth rate ($g_n$) cannot exceed the long-term risk-free rate of the economy ($\text{Risk-Free Rate}$).

---

## 3. Young Growth & Start-up Company Valuation

Valuing early-stage, negative-margin, high-growth technology companies requires specialized adjustments:

1. **Top-Down TAM Revenue Forecasting**: Forecast industry Total Addressable Market (TAM) expansion and target market share rather than extrapolating short-term growth spikes.
2. **Target Margin Trajectory**: Model gradual margin convergence from negative starting margins toward mature peer benchmarks as operating leverage takes effect.
3. **Sales-to-Capital Reinvestment**: Compute required capital reinvestment using the Sales-to-Capital ratio:
   $$\text{Reinvestment}_t = \frac{\Delta\text{Revenue}_{t+1}}{\text{Sales-to-Capital Ratio}}$$
4. **Survival Probability & Distress Adjustment**:
   $$\text{Adjusted Value} = \text{DCF Value} \times (1 - p_{\text{failure}}) + \text{Liquidation Value} \times p_{\text{failure}}$$

---

## 4. Relative Valuation & Multiples

Relative valuation evaluates asset pricing relative to comparable peer companies while controlling for growth, risk, and cash flow differences.

* **Equity Multiples**: $P/E$, Price/Book ($P/B$), Price/Sales ($P/S$).
* **Enterprise Multiples**: $EV/\text{EBITDA}$, $EV/\text{EBIT}$, $EV/\text{Sales}$, $EV/\text{Invested Capital}$.
* **PEG Ratio Control**: Adjust $P/E$ multiples for growth differentials:
  $$\text{PEG Ratio} = \frac{P/E}{\text{Expected Earnings Growth Rate}}$$

---

## 5. Credit Risk & Synthetic Ratings

For unrated corporate debt or private firms, Damodaran estimates cost of debt by mapping the Interest Coverage Ratio to synthetic credit ratings and default spreads:

$$\text{Interest Coverage Ratio} = \frac{\text{EBIT}}{\text{Interest Expense}}$$

$$\text{Cost of Debt} = \text{Risk-Free Rate} + \text{Default Spread(Synthetic Rating)}$$

---

## 6. Real Options Valuation

When cash flows carry significant managerial flexibility, patent protection, or liquidation floors, option pricing (Black-Scholes / Binomial models) is applied:

* **Patents & Undeveloped Reserves**: Modeled as call options on underlying commercial development.
* **Distressed Equity**: Modeled as a call option on total firm assets with strike price equal to face value of debt.

---

## Related Concepts

* [Discounted Cash Flow (DCF)](/valuations/dcf-valuation.md) - Intrinsic valuation methodology based on projected free cash flows.
* [Narrative and Numbers Framework](/playbooks/narrative-and-numbers.md) - Qualitative story translation to quantitative valuation inputs.
* [Young Growth & Tech Company Valuation](/playbooks/young-growth-valuation.md) - Valuation playbook for early-stage and high-growth companies.
* [Relative Valuation Framework](/valuations/relative-valuation.md) - Comparative market multiples framework.
* [Real Options Valuation Framework](/valuations/real-options-valuation.md) - Black-Scholes option pricing applied to corporate real options.
* [Equity Risk Premium (ERP)](/metrics/equity-risk-premium.md) - Forward-looking implied ERP and Country Risk Premium methodology.
* [Reinvestment Rate & Fundamental Growth](/metrics/reinvestment-rate.md) - Linking capital retention and ROIC to organic growth rates.
* [Free Cash Flow (FCF)](/metrics/free-cash-flow.md) - Operating cash flow minus capital expenditures.
* [Synthetic Credit Rating Computation](/computations/synthetic-rating-calc.md) - Interest coverage mapping to default spreads.
* [DCF Valuation Model](/computations/dcf-calc.md) - Attested multi-stage DCF computation.
* [James H. Simons: Quantitative Investment & Model Infrastructure](/playbooks/math2money.md) - Quantitative investment framework, model infrastructure, and culture.
