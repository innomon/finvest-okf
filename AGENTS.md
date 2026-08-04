---
type: Reference
title: "Agent Guidelines & Repository Memory"
description: "Repository instructions, memory rules, and operational guidelines for AI agents operating within the Financial Investment OKF Knowledgebase."
status: stable
---

# Agent Guidelines & Repository Memory (AGENTS.md)

This file contains operational instructions, structural conventions, and memory rules for AI agents (Antigravity, Gemini CLI, subagents) operating within the **Financial Investment OKF Knowledgebase**.

---

## 1. Knowledge Base Standard (OKF v0.2)

All concepts, references, and playbooks in this repository adhere to the **Open Knowledge Format (OKF) v0.2 Specification**.

### Core Requirements
1. **Canonical Taxonomy Specification**: All concept classifications, directory structures, and metadata rules derive from the single canonical specification at [`/references/taxonomy.md`](/references/taxonomy.md).
2. **YAML Frontmatter**: Every concept `.md` file MUST start with a YAML frontmatter block containing a valid `type` key matching the canonical taxonomy:
   ```yaml
   ---
   type: <Concept Type>
   title: "Display Title"
   description: "One-sentence summary."
   tags: [tag1, tag2]
   status: stable
   stale_after: YYYY-MM-DD
   generated: { by: "human:name", at: "2026-07-27T00:00:00Z" }
   ---
   ```
3. **Taxonomy & Concept Types**: See [`/references/taxonomy.md`](/references/taxonomy.md) for full taxonomy definitions:
   - `Asset Class`: Located in `asset-classes/`
   - `Valuation Framework`: Located in `valuations/`
   - `Metric`: Located in `metrics/`
   - `Playbook`: Located in `playbooks/`
   - `Market Structure`: Located in `markets/`
   - `Attested Computation`: Located in `computations/`
   - `Skill` / `Reference`: Located in `references/`
4. **Reserved Filenames**:
   - `index.md`: Directory listing. Root `index.md` MUST carry `okf_version: "0.2"`. Subdirectory `index.md` files contain clean bullet links.
   - `log.md`: Chronological change log formatted with `## YYYY-MM-DD` headings.
5. **Link Format**: Always use absolute bundle-relative links (e.g., `[Title](/category/file.md)`). Ensure bidirectional links (to/fro) are maintained across related concepts.

---

## 2. Available Agent Slash Commands & Skills

Agents can invoke or run scripts for the following skills:

* **`/ingest`** (`scripts/ingest.py`): Ingests unformatted notes and files from `scratch/` into target taxonomy directories, formats YAML frontmatter, updates `index.md` and `log.md`, and validates conformance.
* **`/visualize`** (`scripts/visualize.py`): Recompiles the interactive network graph visualization at `/graph.html`.
* **`/validate`** (`scripts/validate.py`): Audits all repository markdown files for OKF v0.2 compliance and broken links.
* **`/beancount-accounting`** (`references/skills/beancount-accounting/`): Manages plain-text double-entry financial accounting ledgers and exports to Tally, Zoho, or Frappe.
* **`/pdf-processor`** (`references/skills/pdf-processor/`): Extracts financial statements, tables, and charts from PDF reports and prospectuses.
* **`/md-to-pdf`** (`references/skills/md-to-pdf/`): Generates styled PDF reports from OKF briefs and playbooks.
* **`/md-to-epub`** (`references/skills/md-to-epub/`): Compiles Markdown collections into EPUB e-books.

---

## 3. Financial Attestation Rules

* Deterministic financial calculations (CAGR, WACC, Sharpe Ratio, DCF Valuation) MUST be recorded as `type: Attested Computation` under `computations/`.
* Every Attested Computation concept MUST specify `runtime: python`, parameter inputs, and link to a Python attester script under `references/attesters/`.
* Attester scripts MUST exit with status `0` and return JSON verdicts (`PASS` / `FAIL`).

---

## 4. Workflows for Adding Knowledge

1. Place raw drafts in `scratch/`.
2. Run `/ingest` or `python3 scripts/ingest.py scratch/manifest.json`.
3. Run `/validate` to ensure 0 errors.
4. Run `/visualize` to update `graph.html`.

---

## 5. Security & Privacy Rules (CRITICAL)

* **NEVER SAVE SECRETS OR SENSITIVE DATA**: AI agents MUST NEVER store, commit, log, or hardcode personal identifiable information (PII), API keys, passwords, authentication tokens, credentials, or private financial account numbers anywhere in this repository.
* **Environment Variables**: Store sensitive credentials exclusively in `.env` or `.env.local` files, which MUST remain ignored in `.gitignore`.
* **Sanitization on Ingestion**: Inspect and sanitize raw notes in `scratch/` prior to running `/ingest` to ensure no private keys or personal credentials enter concept documents or public git history.
