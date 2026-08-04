---
type: Reference
title: OKF v0.2 Financial Knowledge Taxonomy Specification
description: Canonical taxonomy specification defining concept types, directory structures, YAML frontmatter schemas, link conventions, and ingestion rules.
tags: [taxonomy, okf, specification, reference, standards]
status: stable
stale_after: 2030-12-31
generated: { by: "human:finvest-team", at: "2026-08-04T12:00:00Z" }
---

# Financial Investment Knowledgebase Taxonomy Specification (OKF v0.2)

This document serves as the **single canonical reference** for taxonomy classification, directory structure, frontmatter schemas, link rules, and knowledge ingestion workflows across the **Financial Investment Knowledgebase**.

---

## 1. Directory Structure & Concept Types

All concepts within this repository belong to one of seven standardized taxonomy categories:

| Directory | Concept Type (`type:`) | Description & Content Scope | Examples |
| :--- | :--- | :--- | :--- |
| **`asset-classes/`** | `Asset Class` | Investment asset categories, financial instruments, ownership structures, and asset risk profiles. | Equities, Fixed Income, Real Estate, Commodities, Crypto Assets. |
| **`valuations/`** | `Valuation Framework` | Methodologies and frameworks for assessing asset intrinsic or relative fair value. | DCF Valuation, Comparable Company Analysis, WACC, Relative Valuation, Real Options. |
| **`metrics/`** | `Metric` | Quantitative financial metrics, profitability ratios, risk-adjusted performance measures, and growth formulas. | Sharpe Ratio, CAGR, ROIC, Free Cash Flow, P/E Ratio, Implied ERP, Reinvestment Rate. |
| **`playbooks/`** | `Playbook` | Strategic investment workflows, fundamental analytical frameworks, portfolio management protocols, quantitative model-building guides, research briefs, transcripts, and monographs. | Value Investing Framework, Portfolio Rebalancing, Risk Management, Narrative & Numbers, Young Growth Valuation, Simons Master Playbook, Damodaran Master Playbook. |
| **`markets/`** | `Market Structure` | Financial market mechanics, trading venues, liquidity tiers, exchange rules, and credit markets. | Equity Markets, Bond Markets. |
| **`computations/`** | `Attested Computation` | Deterministic mathematical calculations with associated Python attester scripts and verification receipts. | CAGR Calc, WACC Calc, Sharpe Ratio Calc, DCF Model Calc, Synthetic Rating Calc. |
| **`references/`** | `Reference` / `Skill` | System operational specifications, agent skills, tool specifications, model comparison briefs, and taxonomy specifications. | Taxonomy Spec, Beancount Skill, Ingest Skill, Visualize Skill, PDF Processor Skill, Qlib Guide. |

---

## 2. YAML Frontmatter Requirements

Every non-reserved concept `.md` file MUST start with a valid YAML frontmatter block:

```yaml
---
type: <Concept Type>
title: "Display Title of Concept"
description: "One-sentence summary of the concept."
tags: [tag1, tag2, tag3]
status: stable
stale_after: YYYY-MM-DD
generated: { by: "human:name", at: "2026-08-04T12:00:00Z" }
---
```

### Reserved Filenames (Special Cases)
* **`index.md` (Root)**: Contains `okf_version: "0.2"` in frontmatter. Lists all top-level taxonomy categories and key concept files.
* **`index.md` (Subdirectories)**: MUST NOT contain YAML frontmatter. Contains directory description and bullet links to all category concepts.
* **`log.md`**: MUST NOT contain YAML frontmatter. Chronological log formatted with `## YYYY-MM-DD` date headings.

---

## 3. Bidirectional Linking Specification (To / Fro)

Ingested concept files must be fully connected to the knowledge graph topology:

1. **Inbound Links (Links To)**: Every concept `.md` file MUST contain a `# Related Concepts` section with absolute bundle-relative links (`* [Title](/category/file.md)`) pointing to related concepts across categories.
2. **Outbound Links (Links Fro)**: Existing related concept documents MUST be updated to link back to newly ingested concepts in their `# Related Concepts` sections.
3. **Index Links**: Both `<category>/index.md` and root `index.md` MUST include links and summaries for newly added concept files.

---

## 4. Attested Computation Rules

* Financial calculations (e.g., CAGR, WACC, Sharpe Ratio, DCF, Synthetic Credit Rating) MUST be stored under `computations/` as `type: Attested Computation`.
* Every Attested Computation file MUST specify parameter inputs, formula definitions, and link to a Python attester script under `references/attesters/`.
* Attester scripts MUST exit with status `0` and return JSON verdicts (`PASS` / `FAIL`).

---

## 5. Verification & Visualization Workflow

After adding or modifying any concept document or taxonomy structure:
1. Run `/validate` (`python3 scripts/validate.py`) to confirm 0 errors and valid YAML frontmatter + link integrity.
2. Run `/visualize` (`python3 scripts/visualize.py`) to recompile `graph.html` and update the interactive network topology graph.

---

## Related Concepts

* [OKF Ingestion Skill](/references/skills/ingest/SKILL.md)
* [OKF Validation Skill](/references/skills/validate/SKILL.md)
* [OKF Visualization Skill](/references/skills/visualize/SKILL.md)
* [References Directory](/references/index.md)
