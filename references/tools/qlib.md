---
type: Reference
title: Microsoft Qlib Quantitative Investment Platform
description: Overview, architecture, and integration guide for Microsoft Qlib, an AI-oriented quantitative investment platform.
tags: [tool, quantitative-finance, ai-investing, backtesting, factor-library, qlib]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: microsoft-qlib-github
    resource: https://github.com/microsoft/qlib
    title: Microsoft Qlib GitHub Repository
    author: team:microsoft-research
    last_modified: 2026-03-01
    usage_count: 35000
  - id: qlib-docs
    resource: https://qlib.readthedocs.io/
    title: Microsoft Qlib Documentation & Tutorials
    author: team:microsoft-research
    last_modified: 2026-02-15
    usage_count: 28000
usage_window: { from: 2026-01-01, to: 2026-06-30 }
---

# Overview

**Microsoft Qlib** is an open-source, AI-oriented quantitative investment platform developed by Microsoft Research.[^microsoft-qlib-github] It spans the entire quantitative investment workflow: data processing, financial factor engineering, model training, portfolio optimization, backtesting, and execution.[^qlib-docs]

# Key Capabilities

| Layer | Functionality & Components |
| --- | --- |
| **Data Layer** | High-performance binary data format (`qlib-data`), point-in-time financial metrics, daily/intraday prices. |
| **Factor Engineering** | Built-in expression engine and pre-packaged factor libraries (e.g. `Alpha158`, `Alpha360`). |
| **Model Layer** | Machine learning models (LightGBM, XGBoost, CatBoost) and deep learning models (GRU, Transformer, GAT). |
| **Backtesting & Execution** | Event-driven backtesting engine accounting for order execution slip, market impact, and transaction costs. |
| **Portfolio Management** | Mean-Variance Optimization (MVO), Risk Parity, and Reinforcement Learning (RL) portfolio allocation. |

# Integration with OKF Knowledgebase

1. **Attested Computations (`computations/`)**:
   * Qlib model predictions and factor expressions serve as sanctioning engines for [Attested Computations](/computations/index.md).
   * Attester scripts in `references/attesters/` verify that Qlib factor extraction scripts produce expected output values without data leakage.

2. **Investment Playbooks (`playbooks/`)**:
   * Quantitative trading strategies detailed in [Value Investing Framework](/playbooks/value-investing-framework.md) or portfolio rebalancing strategies invoke Qlib models for signal generation.

3. **Tool Scripts (`references/tools/qlib/`)**:
   * Custom runner scripts and config YAML files sit under `references/tools/qlib/` as executable reference assets.

4. **Open-Source Alternatives**:
   * For comparative evaluation against vectorbt, LEAN, FinRL, FinGPT, and Backtrader, see [Open-Source Alternatives to Qlib](/references/tools/alt-qlib.md).

5. **Automated R&D and Factor Mining**:
   * For autonomous factor mining and joint factor-model co-optimization powered by LLMs, see [Microsoft RD-Agent Framework](/references/tools/rd-agent.md).

[^microsoft-qlib-github]: Microsoft Qlib GitHub Repository
[^qlib-docs]: Microsoft Qlib Documentation & Tutorials
