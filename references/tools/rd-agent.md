---
type: Reference
title: Microsoft RD-Agent Automated R&D Framework
description: Technical report on Microsoft RD-Agent (arXiv:2505.14738), an LLM-powered dual-agent system for automated data-driven AI research, factor mining, and model co-optimization.
tags: [tool, quantitative-finance, ai-investing, automated-research, llm-agents, factor-mining, qlib, rd-agent]
status: stable
stale_after: 2027-07-27
generated: { by: human:finvest-team, at: 2026-07-27T00:00:00Z }
verified: { by: human:chief-investment-officer, at: 2026-07-27T00:00:00Z }
sources:
  - id: rd-agent-github
    resource: https://github.com/microsoft/RD-Agent
    title: Microsoft RD-Agent GitHub Repository
    author: team:microsoft-research
  - id: rd-agent-paper
    resource: https://arxiv.org/abs/2505.14738
    title: "R&D-Agent: Automating Data-Driven AI Solution Building Through LLM-Powered Automated Research, Development, and Evolution"
    author: team:microsoft-research
---

# Executive Summary

**RD-Agent** (R&D-Agent) is an open-source, LLM-powered multi-agent framework developed by Microsoft Research Asia to automate the end-to-end research and development (R&D) process for data-driven AI solutions.[^rd-agent-github] Introduced in the paper *"R&D-Agent: Automating Data-Driven AI Solution Building Through LLM-Powered Automated Research, Development, and Evolution"* (arXiv:2505.14738), RD-Agent addresses the bottleneck of manual iteration in machine learning engineering (MLE), factor mining, and financial model discovery.[^rd-agent-paper]

A key specialized domain of the framework is **R&D-Agent(Q)**, which integrates natively with [Microsoft Qlib Platform](/references/tools/qlib.md) to automate quantitative trading strategy development through joint factor-model co-optimization.

---

# Architecture & Core Mechanisms

RD-Agent models R&D as a structured, closed-loop process driven by two collaborating specialized LLM agents working across multiple exploration traces:

```
                  +-----------------------------------+
                  |         Researcher Agent          |
                  |  - Formulates Hypotheses          |
                  |  - Generates R&D Ideas            |
                  |  - Evaluates Domain Priors        |
                  +-----------------+-----------------+
                                    |
                             Hypothesis / Plan
                                    v
                  +-----------------+-----------------+
                  |         Developer Agent           |
                  |  - Code Generation (Co-STEER)     |
                  |  - Execution & Environment      |
                  |  - Self-Debugging & Refactoring |
                  +-----------------+-----------------+
                                    |
                             Executable Code
                                    v
                  +-----------------+-----------------+
                  |       Backtest / Evaluation       |
                  |  - Performance Feedback           |
                  |  - Metric Attestation             |
                  +-----------------+-----------------+
                                    |
                           Empirical Feedback
                                    +-----------------+ (Loop Back to Researcher)
```

### 1. Dual-Agent System: Researcher & Developer
* **Researcher Agent (Ideation & Planning)**:
  * Analyzes historical experimental results and domain priors.
  * Generates hypothesis-driven R&D proposals (e.g. mathematical factor definitions, neural architecture tweaks, preprocessing pipelines).
  * Formulates goal-aligned prompts that encapsulate domain constraints.
* **Developer Agent (Execution & Refactoring)**:
  * Implements executable code (Python, PyTorch, Qlib expressions) based on the Researcher's specifications via the **Co-STEER** code-generation framework.
  * Handles syntax errors, runtime exceptions, and execution context debugging iteratively.

### 2. Multi-Trace Evolution & Multi-Armed Bandit Scheduling
* **Multi-Trace Parallel Search**: Rather than relying on a single linear chain of thought, RD-Agent maintains multiple exploration "traces" simultaneously.
* **Cross-Trace Knowledge Exchange**: Successful ideas from one branch are shared across parallel traces to avoid redundant paths and prevent convergence on local optima.
* **Bandit-Guided Selection**: Uses multi-armed bandit algorithms to balance *exploration* (trying novel factor/model hypotheses) against *exploitation* (refining high-performing strategy branches).

---

# Domain Application: R&D-Agent(Q) for Quantitative Finance

In quantitative finance, factor discovery and predictive model training have traditionally been isolated in separate research silos. **R&D-Agent(Q)** bridges this gap by unifying factor mining and model architecture optimization into a joint co-optimization loop built on top of [Microsoft Qlib Platform](/references/tools/qlib.md).

### Key Features of R&D-Agent(Q):
1. **Coordinated Factor-Model Co-Optimization**:
   * Simultaneously evolves feature expressions (factors) and machine learning models ([GBDT / Neural Nets](/references/models/gbdt-vs-neural-nets.md)).
   * Ensures that newly generated factors explicitly complement the loss function and feature processing mechanics of the model.

2. **Qlib Infrastructure Integration**:
   * Uses `qlib-data` for high-throughput daily/intraday point-in-time financial data.
   * Leverages Qlib's backtesting and portfolio optimization engine (MVO, Risk Parity) to compute real-market feedback metrics (Information Ratio, Sharpe Ratio, Turnover).
3. **Verifiable Code Generation**:
   * Emits deterministic, fully interpretable Python scripts and mathematical expression trees (e.g. `Alpha158` extensions), completely eliminating LLM execution hallucinations.

### Empirical Benchmarks
* **Quantitative Strategy Performance**: R&D-Agent(Q) achieves up to **2× higher annualized returns** compared to standard factor baseline libraries (e.g. `Alpha158`), while requiring **70% fewer total factors** due to superior signal efficiency.
* **MLE-Bench Performance**: On OpenAI's **MLE-Bench** benchmark (evaluating 75 Kaggle machine learning competitions), RD-Agent established top-tier performance for autonomous end-to-end data science solution building.

---

# Feature & Capability Matrix

| Feature | Description | OKF Integration Point |
| --- | --- | --- |
| **Dual-Agent Co-Optimization** | Researcher (ideation) + Developer (code/debug) feedback loop | Workflow pattern for automated playbook creation |
| **Multi-Trace Evolution** | Parallel exploration traces with bandit-driven tree search | High-dimensional strategy hyperparameter search |
| **Qlib Infrastructure** | Native integration with [Qlib](/references/tools/qlib.md) factor expression engines | Direct signal source for `computations/` attesters |
| **Verifiable Code Receipts** | Emits executable Python factor and model scripts | Validated against attester scripts in `references/attesters/` |
| **MLE-Bench Benchmark** | Validated performance across 75 competitive ML benchmarks | Research benchmark standard for AI agents |

---

# Integration with OKF Knowledgebase

1. **Quantitative Factor & Model Mining**:
   * Strategies generated by RD-Agent serve as the automated engine for [Microsoft Qlib Platform](/references/tools/qlib.md) and complement manually designed strategies in [Open-Source Qlib Alternatives](/references/tools/alt-qlib.md).
2. **Attested Computations (`computations/`)**:
   * Performance receipts (Sharpe Ratio, CAGR, Drawdown) generated by RD-Agent backtest traces are validated against attester scripts in [Attested Computations](/computations/index.md).
3. **Execution Playbooks (`playbooks/`)**:
   * Systematic signal generation pipelines produced by RD-Agent inform execution rules in [Value Investing Framework](/playbooks/value-investing-framework.md) and [Risk Management](/playbooks/risk-management.md).

[^rd-agent-github]: Microsoft RD-Agent GitHub Repository: https://github.com/microsoft/RD-Agent
[^rd-agent-paper]: arXiv:2505.14738 - "R&D-Agent: Automating Data-Driven AI Solution Building Through LLM-Powered Automated Research, Development, and Evolution"
