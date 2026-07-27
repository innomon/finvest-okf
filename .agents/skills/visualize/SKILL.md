---
name: visualize
description: Generate or update the interactive Financial Investment OKF knowledge graph visualizer (graph.html).
---

# Visualize Slash Command (/visualize)

This skill updates the interactive OKF knowledge base network graph by running `scripts/visualize.py`.

## When to Activate

Activate this skill when the user runs the `/visualize` slash command, or when they want to visualize the financial knowledge network, cross-concept links, and computational attestations.

## Execution Procedure

1. **Run the Visualizer Script**:
   ```bash
   python3 scripts/visualize.py
   ```
2. **Confirm Output**:
   Check that `graph.html` is generated at the repository root.
3. **Display Summary**:
   Point the user to [graph.html](file:///home/innomon/Documents/finvest-okf/graph.html) and summarize the compiled node and link counts.
