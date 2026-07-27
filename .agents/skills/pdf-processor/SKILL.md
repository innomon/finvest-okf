---
name: pdf-processor
type: Skill
title: Financial PDF Processing & Extraction Skill
description: Extract structured text, tables, financial statements, and figures from financial PDFs (annual reports, prospectuses, 10-K filings) for OKF ingestion.
status: stable
---

# Skill: Financial PDF Processing

This skill processes financial PDF documents (such as 10-K annual reports, equity research PDFs, mutual fund prospectuses, and bank/brokerage statements) for extraction into structured OKF markdown files.

## Instructions

1. **Validation & Extraction**: Use `pdfcpu validate` and `pdfcpu extract -m text` or `pdftotext` to extract structured financial tables and prose.
2. **Table Parsing**: Format financial statements (Income Statement, Balance Sheet, Cash Flows) into GitHub-Flavored Markdown tables.
3. **Image & Chart Extraction**: Extract embedded financial charts and figures using `pdfcpu extract -m image` into `scratch/` for OKF ingestion.
4. **Safety**: Perform operations non-destructively; never overwrite original financial source PDFs.

## CLI Command Quick Reference

| Command | Description |
| :--- | :--- |
| `pdfcpu validate input.pdf` | Validate PDF integrity. |
| `pdfcpu extract -m text input.pdf outDir` | Extract raw text and financial tables. |
| `pdfcpu extract -m image input.pdf outDir` | Extract embedded charts and infographics. |
| `pdfcpu merge out.pdf in1.pdf in2.pdf` | Merge multi-part financial filings into single PDF. |
| `pdfcpu optimize input.pdf` | Reduce PDF file size. |
