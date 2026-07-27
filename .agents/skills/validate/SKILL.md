---
name: validate
description: Audit the repository for OKF v0.2 spec compliance, YAML frontmatter validity, link integrity, and reserved file structures.
---

# Validate Slash Command (/validate)

This skill audits the OKF knowledge base by running `scripts/validate.py`.

## When to Activate

Activate this skill when the user runs `/validate`, or when verifying repository integrity after adding or editing concepts.

## Execution Procedure

1. Run `python3 scripts/validate.py`.
2. Inspect validation log output.
3. Report any broken links, missing frontmatter keys, or non-conformant markdown files.
