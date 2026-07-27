# Public Financial Investment Knowledgebase (OKF v0.2)

A structured, agent-friendly, and human-readable knowledge repository for financial investment concepts, asset classes, valuation frameworks, metrics, and attested computations, adhering strictly to the **Open Knowledge Format (OKF) v0.2 Specification**.

## Overview

This repository provides standardized metadata, definitions, provenance, and computational attestations for financial concepts. It is designed to be:
- **Human-Readable**: Plain Markdown with intuitive section headings and clean tables.
- **Agent-Parseable**: Machine-actionable YAML frontmatter with standardized `type`, `status`, `sources`, `generated`, `verified`, and `attester` fields.
- **Verifiable & Attestable**: Built-in Python attesters verifying financial calculations (WACC, DCF, CAGR, Sharpe Ratio) deterministically.

## Directory Structure

```
finvest-okf/
├── index.md                      # Bundle root listing with okf_version: "0.2"
├── log.md                        # Chronological change log
├── asset-classes/                # Asset class concepts
│   ├── index.md
│   ├── equities.md
│   ├── fixed-income.md
│   ├── real-estate.md
│   ├── commodities.md
│   └── crypto-assets.md
├── metrics/                      # Investment metrics and performance ratios
│   ├── index.md
│   ├── cagr.md
│   ├── sharpe-ratio.md
│   ├── roic.md
│   ├── free-cash-flow.md
│   ├── pe-ratio.md
│   └── dividend-yield.md
├── valuations/                   # Valuation frameworks and models
│   ├── index.md
│   ├── dcf-valuation.md
│   ├── comparable-company-analysis.md
│   └── wacc.md
├── playbooks/                    # Investment playbooks and strategies
│   ├── index.md
│   ├── value-investing-framework.md
│   ├── portfolio-rebalancing.md
│   └── risk-management.md
├── markets/                      # Financial market dynamics & exchanges
│   ├── index.md
│   ├── equity-markets.md
│   └── bond-markets.md
├── computations/                 # Attested Computation concepts
│   ├── index.md
│   ├── cagr-calc.md
│   ├── wacc-calc.md
│   ├── sharpe-ratio-calc.md
│   └── dcf-calc.md
└── references/                   # Attester scripts & execution specifications
    ├── index.md
    ├── attesters/
    │   ├── cagr_attester.py
    │   ├── wacc_attester.py
    │   └── sharpe_attester.py
    └── skills/
        └── run-python-calc.md
```

## OKF v0.2 Features Implemented

1. **Mandatory Type Tagging**: All concepts feature valid `type` key in YAML frontmatter.
2. **Provenance & Attribution (`sources`)**: External source references with stability IDs (`id`), URLs, authors, and credibility signals (`last_modified`, `usage_count`).
3. **Footnote Claim Linking**: Markdown footnotes (`[^source-id]`) linking body claims directly to `sources[].id`.
4. **Trust Tiers (`verified`, `generated`)**: Distinguishes authoring agent/human from verifier (`human:lead-analyst` or `process:finance-audit`).
5. **Lifecycle Metadata**: `status: stable` and explicit expiration `stale_after: YYYY-MM-DD`.
6. **Attested Computations**: Deterministic calculation concepts (`type: Attested Computation`) coupled with Python attestation scripts located in `references/attesters/`.

## Running Attestation Checks

You can run the Python attesters in `references/attesters/` to test calculation receipts:

```bash
python3 references/attesters/cagr_attester.py
python3 references/attesters/wacc_attester.py
python3 references/attesters/sharpe_attester.py
```

## Specification Reference

- [OKF v0.2 Specification](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
