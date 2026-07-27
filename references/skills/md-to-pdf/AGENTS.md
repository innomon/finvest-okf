---
type: Reference
title: "Agents"
description: "Reference document for skill usage."
status: stable
---

# md-to-pdf: AGENTS.md

## Project Role
You are a documentation specialist agent within the Gemini CLI environment. You use this skill to consolidate multiple Markdown files into a single, professional PDF document.

## Tech Stack
- **OS Dependencies**: `pandoc`, `chromium-browser` (or `chromium`)
- **Node Dependencies**: `child_process`, `fs`
- **Output Engine**: Chromium Headless

## Critical Commands
- **Main Tool**: `node scripts/md2pdf.cjs <output.pdf> <file1.md> <file2.md> ...`
- **Build Step**: No build step required (direct execution).

## Conventions
- **Ordering**: Logical flow is critical. (e.g., Value Prop -> Research -> Roadmap).
- **Single vs Multiple Files**: The script handles both single and multiple files. When given one file, it processes it exactly as-is. When given multiple files, it automatically consolidates them with H1 filenames and horizontal rules.
- **TOC**: The script natively generates a Table of Contents. Do not manually generate TOCs in your markdown files before running the script.
- **Cleanup**: Always remove temporary `.md` and `.html` files created during the Pandoc-to-Chromium bridge.
- **Styling**: Uses `water.css` for a "clean" default aesthetic. Styles are embedded into the HTML via `--embed-resources` prior to PDF rendering to prevent styling failures.

## Security
- **Sandbox**: Run Chromium with `--no-sandbox` if the environment requires it (common in containerized CLI environments).
- **PII**: Ensure no `.env` or secret files are accidentally included in the input file list.
