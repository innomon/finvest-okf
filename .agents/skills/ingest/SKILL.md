---
name: ingest
description: Ingest unformatted markdown files and financial assets from scratch/ into the Financial OKF repository structure, format frontmatter, create bidirectional links to/fro, update index/log files, update graph visualization, and clean scratch.
---

# Ingest Slash Command (/ingest)

This skill automates the ingestion of unformatted financial knowledge files, research briefs, transcripts, and assets (e.g., `.md`, `.pdf`, `.png`, `.csv`) from the `scratch/` directory into the structured, OKF-compliant sections of the **Financial Investment Knowledgebase**.

## When to Activate

Activate this skill when the user runs the `/ingest` slash command, or when they request to process unorganized files or newly created documents from `scratch/` or the root workspace into the repository taxonomy.

## Execution Procedure

### 1. Scan the Scratch Directory & Work Environment
Scan `scratch/` (or specified uningested files) using `list_dir`. Identify files requiring ingestion, frontmatter formatting, and taxonomy placement. If no uningested files are found, report to the user and terminate.

### 2. Financial Knowledge Taxonomy Classification
Categorize each file strictly according to the single canonical taxonomy specification defined in [`/references/taxonomy.md`](/references/taxonomy.md). Read the canonical taxonomy specification using `view_file` to determine the target directory, required `type:` YAML frontmatter value, and metadata schema rules.

### 3. Establish Bidirectional Linking (Links To / Links Fro)
Ingested documents MUST NOT exist as isolated nodes in the knowledge graph. Bidirectional links must be established:

* **Inbound Links (Links To)**:
  * Inside the newly ingested document, include a `# Related Concepts` section containing absolute bundle-relative links (`* [Title](/category/file.md)`) pointing to all relevant existing concepts across the repository (e.g., related Asset Classes, Valuation Frameworks, Metrics, Playbooks, Market Structures, Computations).
* **Outbound Links (Links Fro)**:
  * Inspect existing related concept documents in the repository.
  * Edit the `# Related Concepts` sections of those related documents to add an absolute bundle-relative link pointing back to the newly ingested file (`* [Ingested Title](/category/ingested-file.md)`).
* **Directory & Root Indexing**:
  * Ensure the category index file (`<category>/index.md`) contains a bullet link and description for the new file.
  * Ensure the root `index.md` file contains a bullet link under the appropriate section header.

### 4. Generate Ingestion Manifest
Save `scratch/ingest_manifest.json` with destination paths and valid OKF v0.2 frontmatter:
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

### 5. Execute Ingestion Script & Log Updates
Run the helper script to move files, inject frontmatter, update indexes, and log changes:
```bash
python3 scripts/ingest.py scratch/ingest_manifest.json
```

### 6. Validate & Synchronize Knowledge Graph
After file movement and link creation:
1. Run `/validate` (`python3 scripts/validate.py`) to confirm 0 errors and valid YAML frontmatter + link integrity across all Markdown files.
2. Run `/visualize` (`python3 scripts/visualize.py`) to recompile `graph.html` and update the interactive network topology.

### 7. Final Report
Confirm successful ingestion, list target file locations, verify bidirectional link creation across related documents, and report OKF v0.2 validation status.
