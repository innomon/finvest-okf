---
type: Skill
title: OKF Ingest Skill
description: Skill specification for ingesting unformatted markdown notes, research briefs, and assets into the Financial OKF knowledgebase with bidirectional linking (to/fro), taxonomy updates, and graph visualization.
status: stable
---

# Skill: OKF Ingestion

Execution specification for the `/ingest` command. Ingests raw `.md` files and assets from `scratch/` into structured sections according to the canonical taxonomy specification ([`/references/taxonomy.md`](/references/taxonomy.md)), establishes bidirectional links to/fro related concepts, updates directory and root index files, logs changes, and triggers graph visualizer compilation.

