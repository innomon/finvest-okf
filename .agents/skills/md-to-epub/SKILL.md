---
name: md-to-epub
description: Professional Markdown to EPUB conversion optimized for technical books. Use when you need to bundle multiple Markdown files into a high-quality, Kindle-compatible EPUB e-book with code styling and math support.
---

# Md To Epub

## Overview

This skill enables the automated conversion of technical Markdown content into professional EPUB3 formatted e-books. It specifically handles technical challenges like mathematical formulas (via images for compatibility) and code block wrapping for mobile e-readers.

## Workflow

1.  **Preparation**: Ensure all Markdown files are finalized and a cover image (PNG/JPG) is available.
2.  **Metadata**: Define book metadata (title, author, etc.) in a YAML file.
3.  **Styling**: Use the provided `assets/style.css` for professional technical typography.
4.  **Conversion**: Run the `scripts/md_to_epub.sh` script to bundle the files.

## Bundled Resources

### scripts/
*   `md_to_epub.sh`: The core automation script. It copies your Markdown files to a temporary directory, applies pre-processing for EPUB compatibility, and runs `pandoc`.
*   `pre_process_md.py`: A Python helper that ensures all bullet points are preceded by a newline. This fixes a common EPUB rendering bug where lists are collapsed into paragraphs.

### references/
*   `epub-metadata-template.yaml`: A template for the required book metadata.

### assets/
*   `style.css`: A CSS stylesheet optimized for technical books, featuring:
    *   `white-space: pre-wrap` for code blocks (critical for mobile).
    *   Professional serif body text and sans-serif headers.
    *   Stylized blockquotes and tables.

## Usage Example

```bash
./scripts/md_to_epub.sh \
  book.epub \
  cover.png \
  metadata.yaml \
  assets/style.css \
  intro.md ch1.md ch2.md
```
