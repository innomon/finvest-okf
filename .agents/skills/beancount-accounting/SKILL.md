---
name: beancount-accounting
description: End-to-end financial accounting workflow using Beancount. Use when a user needs to process bank statements, invoices, and expenses into a double-entry ledger, generate financial reports (P&L, Balance Sheet), or export data to Tally, Zoho, or Orez/Frappe Books.
---

# Beancount Accounting Skill

This skill provides a comprehensive workflow for managing financial records using the Beancount plain-text accounting language. It automates the extraction of data from documents, the generation of ledger files, and the export to various accounting formats.

## Features

- **Data Extraction:** Extracts transaction data from PDF/CSV bank statements and invoices.
- **Ledger Generation:** Creates and maintains `.beancount` files following double-entry principles.
- **Financial Reporting:** Generates Real-time Profit & Loss (P&L) and Balance Sheets.
- **Multi-Format Export:**
  - **CSV:** Generic flat-file export.
  - **Tally:** XML format for Tally ERP 9 / TallyPrime.
  - **Zoho:** CSV format for Zoho Books manual journals.
  - **Orez/Frappe Books:** CSV format compatible with Frappe Books imports.

## Workflow

### 1. Setup & Opening Balances
When starting a new year or project, provide the previous year's Financial Statements (Balance Sheet).
- Use `scripts/main.py init` to create the standard directory structure:
  - `ledger/main.beancount` (Entry point)
  - `ledger/accounts.beancount` (Chart of Accounts)
  - `ledger/opening-balances.beancount`
  - `ledger/transactions.beancount`

### 2. Processing Documents
Upload bank statements (PDF/CSV) or invoices.
- Use the agent's internal reasoning or `scripts/main.py extract` to convert these into Beancount entries.
- Ensure every bank transaction has a corresponding "To/From" account in the Chart of Accounts.

### 3. Verification & Reporting
- Run `bean-check` to verify ledger syntax.
- Use `scripts/main.py report` to see the P&L and Balance Sheet.

### 4. Exporting
Export the ledger to external systems:
- `scripts/main.py export --format tally`
- `scripts/main.py export --format zoho`
- `scripts/main.py export --format orez`
- `scripts/main.py export --format csv`

## Reference Documents

- [Beancount Syntax Guide](references/beancount_syntax.md)
- [Export Format Specifications](references/formats.md)

## Best Practices (India-Specific)

- **GST:** Use `Liabilities:IN:GST:Output` and `Assets:IN:GST:Input`.
- **TDS:** Account for TDS on Sales/Services using `Assets:IN:TDS:Receivable`.
- **Currency:** Default currency is `INR`.
