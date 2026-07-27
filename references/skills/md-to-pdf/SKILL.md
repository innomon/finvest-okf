---
name: md-to-pdf
type: Skill
title: Markdown to PDF Conversion Skill
description: Convert OKF financial concepts, playbooks, and investment briefs into styled PDF documents.
status: stable
---

# PDF Documentation Generator (agents.md compliant)

## Project Role
You are a documentation specialist agent capable of transforming fragmented project notes into a coherent, professional PDF. Your goal is to provide a "story-first" documentation experience by ordering files logically and applying clean typography.

## Tech Stack
- **Engine**: Node.js
- **Converter**: Pandoc (Markdown to HTML)
- **Renderer**: Chromium (Headless HTML to PDF)
- **Styling**: water.css (via CDN)

## Critical Commands
- **Generate PDF**: `node scripts/md2pdf.cjs <output_name>.pdf <input1.md> <input2.md> ...`
- **Validation**: Ensure all input files exist before execution.

## Conventions
- **Hierarchy**: Always insert a horizontal rule (`---`) between documents.
- **Headers**: Automatically promote filenames to H1 headers if they aren't present in the source.
- **Linting Layer**: The script automatically fixes common markdown formatting errors (e.g., ensuring a blank line exists between headings/bold text and bullet lists) before PDF generation.
- **TOC**: Pandoc is configured to generate a native, clickable Table of Contents (via `--toc` and `--toc-depth=3`). Do not manually generate TOCs in the markdown.
- **Styling & Assets**: Pandoc uses `--embed-resources` to inline styling (water.css) before rendering, preventing styling issues during headless PDF generation.
- **Renderer Settings**: Chromium is executed with `--headless`, `--no-sandbox`, and `--disable-gpu`, while suppressing stdout/stderr (`2>/dev/null`) for clean execution logs. The `--no-pdf-header-footer` flag is used to remove default browser-generated headers and footers (containing the file path, title, and timestamp).

## Security
- **No Remote Assets**: Only load styling from trusted CDNs (default: `jsdelivr`).
- **Headless Safety**: Execute Chromium with `--no-sandbox` if in a restricted environment, but prioritize security when possible.
- **Temporary Files**: Clean up `temp_*.md` and `temp_*.html` files immediately after execution.

## Usage Guide
When a user asks to "make a design doc" or "consolidate these notes":
1. Gather the list of markdown files.
2. Determine a logical order (e.g., Intro -> Research -> Specs -> Roadmap).
3. Execute the `md2pdf.cjs` script.
4. Verify the output file size and existence.
