---
type: Market Structure
title: NSE Broker & Market Data APIs
description: Overview of trading broker APIs, market data providers, and SEBI 2026 regulatory compliance for algorithmic trading on the National Stock Exchange.
tags: [markets, broker-api, nse, algo-trading, sebi]
status: stable
generated: { by: human:finvest-ingest, at: 2026-07-28T11:30:51.788701+05:30 }
---

API to trade on the National Stock Exchange (NSE) in 2026, the landscape is divided between **Broker APIs** (for placing trades) and **Data APIs** (for pure market analysis).

Under SEBI's 2026 guidelines, most retail traders use APIs provided by registered brokers to ensure compliance with algorithmic trading regulations.

### 1. Top Broker Trading APIs (Order Placement & Data)

These APIs allow you to programmatically buy/sell stocks, F&O, and currencies while streaming live market data.

| API Name | Provider | Key Features | Pricing (Approx.) |
| --- | --- | --- | --- |
| **Kite Connect** | Zerodha | Most popular; excellent documentation; robust Python (PyKiteConnect) and Node.js SDKs. | ₹2,000/month |
| **Upstox API** | Upstox | **Free for 2026**; ultra-low latency (<45ms); Tick-by-tick (TBT) data available. | ₹0 (Limited time) |
| **SmartAPI** | Angel One | Free to use; supports WebSocket for streaming; good for those who want a larger ecosystem. | Free |
| **Dhan HQ** | Dhan | Built for scalpers; provides superfast order slicing and 1-second candles via API. | Free |
| **Fyers API** | Fyers | Known for high-quality historical data and easy-to-use Python bridge. | Free |

---

### 2. Specialized Data APIs (Analysis Only)

If you don't need to place trades but need high-fidelity NSE data for a dashboard or backtesting, these providers are specialized:

* **TrueData:** The gold standard for real-time NSE feed (L1/L2 data). They provide WebSockets and REST APIs for Equities and F&O.
* **Alpha Vantage:** Best for global investors. In 2026, they offer 500+ daily calls on their free tier with decent coverage of Indian large-cap stocks.
* **GlobalData / iTick:** Useful if you need cross-exchange data (NSE + International) in a single JSON format.

---

### 3. Critical Regulatory Checklist (SEBI 2026)

Since April 2026, SEBI has tightened the rules for API trading. If you are building a system, keep these in mind:

* **Retail Algo Framework:** All API-based trades must be tagged as "Algo" or "Non-Algo." Most brokers handle this via a mandatory "Strategy ID" in the API header.
* **Order-to-Trade Ratio (OTR):** Avoid "spamming" the exchange with too many order modifications or cancellations. If your OTR is too high, exchanges may impose penalties or block your API key.
* **Two-Factor Authentication (2FA):** You must implement a secure login flow (usually TOTP) to generate your daily `access_token`.

### 4. How to Get Started

1. **Open an account** with one of the brokers above (Upstox or Angel One are currently the most cost-effective for developers).
2. **Create an App** in their developer portal to receive your `API Key` and `API Secret`.
3. **Authenticate** using a daily TOTP (Time-based One-Time Password) to generate an active session.
4. **Install SDKs:** For example, in Python:
```bash
pip install upstox-python-sdk  # or kiteconnect

```



