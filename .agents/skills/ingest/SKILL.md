---
name: ingest
description: Ingest unformatted markdown files and financial assets from scratch/ into the Financial OKF repository structure, format frontmatter, update index/log files, and clean scratch.
---

# Ingest Slash Command (/ingest)

This skill automates the ingestion of unformatted financial knowledge files and assets (e.g. `.md`, `.pdf`, `.png`, `.csv`) from the `scratch/` directory into the structured, OKF-compliant sections of the **Financial Investment Knowledgebase**.

## When to Activate

Activate this skill when the user runs the `/ingest` slash command, or when they request to process unorganized files from the `scratch/` directory.

## Execution Procedure

### 1. Scan the Scratch Directory
Scan `scratch/` using `list_dir`. If empty, report to the user and terminate.

### 2. Financial Knowledge Taxonomy Classification
Categorize each file into the appropriate repository section:

* **Asset Classes (`asset-classes/`)**:
  * `type: Asset Class`
  * Examples: equities, fixed-income, real-estate, commodities, crypto-assets.
* **Valuation Frameworks (`valuations/`)**:
  * `type: Valuation Framework`
  * Examples: DCF valuation, comparable company analysis, WACC.
* **Financial Metrics & Ratios (`metrics/`)**:
  * `type: Metric`
  * Examples: Sharpe ratio, CAGR, ROIC, Free Cash Flow, P/E ratio, dividend yield.
* **Investment Playbooks (`playbooks/`)**:
  * `type: Playbook`
  * Examples: Value investing framework, portfolio rebalancing, risk management & position sizing.
* **Financial Markets & Exchanges (`markets/`)**:
  * `type: Market Structure`
  * Examples: equity markets, bond markets.
* **Attested Computations (`computations/`)**:
  * `type: Attested Computation`
  * Examples: CAGR calc, WACC calc, Sharpe ratio calc, DCF calc.
* **References & Skills (`references/`)**:
  * `type: Reference` or `type: Skill`
  * Examples: attester scripts, skill specifications, schemas.

### 3. Generate Manifest
Save `scratch/ingest_manifest.json` with move instructions and frontmatter:
```json
[
  {
    "action": "move_and_format",
    "source": "scratch/tech-valuation.md",
    "destination": "valuations/tech-valuation.md",
    "frontmatter": {
      "type": "Valuation Framework",
      "title": "SaaS Valuation Framework",
      "description": "Valuation framework for SaaS companies using ARR multiples.",
      "tags": ["valuation", "saas", "arr"],
      "status": "stable"
    }
  }
]
```

### 4. Execute Ingestion Script
Run the helper script:
```bash
python3 scripts/ingest.py scratch/ingest_manifest.json
```

### 5. Final Report
Confirm successful ingestion, list target file locations, and verify OKF v0.2 conformance.
