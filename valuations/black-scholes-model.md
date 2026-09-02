---
type: Valuation Framework
title: Black-Scholes Option Pricing Framework
description: Analytical valuation framework for pricing European options based on no-arbitrage continuous-time replication, standard normal probability weighting, and volatility dynamics.
tags: [valuation, options-pricing, black-scholes, derivatives, financial-engineering, volatility]
status: stable
stale_after: 2028-12-31
generated: { by: human:finvest-ingest, at: 2026-09-02T18:07:32.267194+05:30 }
---

# Introduction to the Black-Scholes Formula | Khan Academy

**Source**: [Introduction to the Black-Scholes formula | Finance & Capital Markets | Khan Academy](https://www.youtube.com/watch?v=pr-u4LCFYEY)  
**Channel / Speaker**: Khan Academy / Sal Khan  
**Duration**: 10:23  

---

## 1. Executive Summary & Core Concepts

In this lesson from the **Finance & Capital Markets** series, Sal Khan provides an intuitive, conceptual walkthrough of the **Black-Scholes Formula** (often termed the **Black-Scholes-Merton Model**)—widely regarded as one of the most foundational milestones in financial economics.

### Historical Breakthrough
- **Historical Problem**: Option contracts had been traded for centuries across global mercantile and equity exchanges. However, market participants lacked a rigorous, closed-form analytical mathematical framework to determine an option's fair equilibrium price.
- **The Pioneers**:
  - **Fischer Black** and **Myron Scholes** formulated the initial mathematical framework (published in 1973).
  - **Robert C. Merton** expanded and generalized the mathematical rigor, establishing continuous-time dynamic hedging and no-arbitrage equilibrium.
- **Nobel Prize Recognition**: Myron Scholes and Robert Merton were awarded the **1997 Nobel Memorial Prize in Economic Sciences** for this breakthrough. Fischer Black had passed away in 1995 and was posthumously acknowledged by the Nobel committee as an integral co-creator.

### The Intuitive Core
Stripped of complex stochastic calculus, the Black-Scholes formula for a European call option can be understood as an expected payoff equation:

$$\text{Call Option Price} = \Big(\text{What You Get}\Big) - \Big(\text{What You Pay}\Big)$$

$$\mathcal{C} = S_0 \cdot N(d_1) - K \cdot e^{-rT} \cdot N(d_2)$$

Where the value received (the stock) and the value paid (the strike) are weighted by probability terms derived from the cumulative normal distribution and discounted to present value.

```mermaid
graph TD
    A[European Call Option Value C] --> B[Asset Inflow: S0 * N_d1]
    A --> C[Cash Outflow: K * e^-rT * N_d2]
    
    B --> B1["S0: Current Stock Price"]
    B --> B2["N(d1): Delta / Probability-Weighted Stock Delivery Factor"]
    
    C --> C1["K: Strike / Exercise Price"]
    C --> C2["e^-rT: Continuous Discount Factor at Risk-Free Rate r"]
    C --> C3["N(d2): Risk-Neutral Probability of Expiring In-the-Money"]
```

---

## 2. Key Themes & Detailed Breakdown

### A. The Five Input Variables of Option Pricing

Sal Khan highlights the five fundamental parameters required to price a European option:

| Variable | Symbol | Definition & Intuitive Role |
| :--- | :---: | :--- |
| **Current Stock Price** | $S_0$ | The current market spot price of the underlying asset. Higher spot price increases call value. |
| **Exercise / Strike Price** | $K$ | The predetermined contract price at which the call holder may purchase the stock. |
| **Time to Maturity** | $T$ | Duration remaining until option expiration (expressed in years). More time provides greater optionality. |
| **Risk-Free Rate** | $r$ | Continuously compounded annual risk-free yield (e.g., US Treasury rate), used to discount future strike payments. |
| **Volatility** | $\sigma$ | The annualized standard deviation of logarithmic returns $\ln(S_t / S_{t-1})$ of the underlying stock. |

### B. European vs. American Option Conventions
- **European Option**: Can only be exercised precisely on its terminal expiration date $T$. This boundary condition provides the mathematical tractability enabling the closed-form Black-Scholes partial differential equation.
- **American Option**: Can be exercised at any arbitrary time prior to or on expiration date $T$. American options carry an early-exercise premium and generally require numerical methods (such as binomial trees).

### C. Mathematical Anatomy & Normal Distribution Weighting

The Black-Scholes European Call formula is defined as:

$$\mathcal{C} = S_0 \cdot N(d_1) - K e^{-rT} \cdot N(d_2)$$

Where:
$$d_1 = \frac{\ln(S_0 / K) + \left(r + \frac{\sigma^2}{2}\right)T}{\sigma \sqrt{T}}$$

$$d_2 = d_1 - \sigma \sqrt{T} = \frac{\ln(S_0 / K) + \left(r - \frac{\sigma^2}{2}\right)T}{\sigma \sqrt{T}}$$

#### The Role of $N(\cdot)$
- $N(x)$ is the **Cumulative Distribution Function (CDF)** of the standard normal distribution $\mathcal{N}(0, 1)$:
  $$N(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-\frac{u^2}{2}} \, du$$
- Because $N(x)$ represents a probability, its output is bounded:
  $$0 < N(x) < 1$$
- **$N(d_2)$**: Represents the risk-neutral probability that the option will expire in-the-money ($S_T > K$).
- **$N(d_1)$**: Represents the option's sensitivity to the underlying stock price ($\Delta = \frac{\partial \mathcal{C}}{\partial S}$), also scaling the expected conditional asset receipt.

### D. Deep Dive: Why Volatility Drives Option Value

One of the most crucial concepts in option trading is the relationship between price volatility ($\sigma$) and option value ($\mathcal{C}$):

1. **Asymmetry of Payoffs**:
   - Stock ownership exposes the investor to linear downside and linear upside (a "wild ride").
   - A call option holder enjoys unlimited upside participation while downside risk is strictly capped at the initial premium paid.
   - Therefore, a wilder stock (higher dispersion/variance of returns) is far more valuable to an option holder because high volatility increases the probability of reaching deep-in-the-money states without expanding downside loss.

2. **Mathematical Behavior in $d_1$ and $d_2$**:
   - In $d_1$, the term $+\frac{\sigma^2}{2}$ appears in the numerator. As volatility $\sigma$ increases, $d_1$ expands:
     $$\sigma \uparrow \implies d_1 \uparrow \implies N(d_1) \uparrow \implies S_0 \cdot N(d_1) \uparrow \quad \text{("What you get increases")}$$
   - In $d_2$, the term $-\frac{\sigma^2}{2}$ is subtracted in the numerator. As $\sigma$ increases:
     $$\sigma \uparrow \implies d_2 \downarrow \implies N(d_2) \downarrow \implies K e^{-rT} \cdot N(d_2) \downarrow \quad \text{("What you pay decreases")}$$
   - Consequently, both components work synergistically to inflate the call option value:
     $$\frac{\partial \mathcal{C}}{\partial \sigma} > 0 \quad (\text{Strictly Positive Vega})$$

---

## 3. Key Takeaways & Conclusion

1. **Closed-Form Elegance**: The Black-Scholes formula solved a multi-century financial problem by establishing an equilibrium price for European options under no-arbitrage assumptions.
2. **Probability-Weighted Discounted Cash Flows**: The structure boils down to expected stock receipt ($S_0 \cdot N(d_1)$) minus expected discounted strike payment ($K e^{-rT} \cdot N(d_2)$).
3. **Volatility is Value**: Unlike linear stock holders who fear extreme volatility, option buyers benefit directly from volatility due to asymmetric payoff truncation.
4. **Foundation for Implied Volatility**: Because spot price, strike price, risk-free rate, and expiry are directly observable in market quotes, the formula can be inverted to solve for **Implied Volatility (IV)**—the market's forward-looking consensus on risk.

---

# Related Concepts

* [Implied Volatility (IV)](/metrics/implied-volatility.md) - Forward-looking volatility metric derived by inverting the Black-Scholes formula.
* [Real Options Valuation Framework](/valuations/real-options-valuation.md) - Application of Black-Scholes option pricing to corporate investments, patents, and undeveloped reserves.
* [Rules-Based Intraday Options Strategy](/playbooks/upserge-option-trading.md) - Intraday option trading playbook leveraging Greeks, PCR, and VWAP fair value execution.
* [Quantitative Finance Foundations](/playbooks/quantitative-finance-intro.md) - Mathematical modeling, normal return distributions, and portfolio optimization.
* [Equities Asset Class](/asset-classes/equities.md) - Common and preferred equity securities underlying options contracts.
* [OKF Taxonomy Specification](/references/taxonomy.md) - Canonical taxonomy standard governing OKF repositories.
