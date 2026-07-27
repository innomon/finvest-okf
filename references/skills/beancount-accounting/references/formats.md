---
type: Reference
title: "Formats"
description: "Reference document for skill usage."
status: stable
---

# Export Format Specifications

This reference documents the export formats supported by the `beancount-accounting` skill.

## 1. Generic CSV
**Headers:** `Date, Payee, Narration, Account, Amount, Currency`
- Flat file representing each ledger entry line.

## 2. Tally ERP 9 / TallyPrime (XML)
**Structure:** Tally uses `<ENVELOPE>` with `<HEADER>` and `<BODY>`.
- **Masters:** `Tally_Masters.xml` contains the Chart of Accounts.
- **Vouchers:** `Tally_Vouchers.xml` contains Journal entries.
- **Sign Convention:** Tally uses negative for Debits and positive for Credits in `<AMOUNT>`.
- **Mapping:** Beancount account hierarchies must map to standard Tally groups.

## 3. Zoho Books (CSV)
**Headers:** `Journal Date, Notes, Account Name, Debit, Credit, Status`
- **Journal Date:** `YYYY-MM-DD`
- **Notes:** Combination of Beancount's `Payee` and `Narration`.
- **Status:** Defaults to `Published`.
- **Logic:** Multi-line entries must have the same reference to be grouped.

## 4. Orez / Frappe Books (CSV)
**Headers:** `Date, Description, Account, Debit, Credit`
- **Date:** `YYYY-MM-DD`
- **Description:** Combined `Payee` and `Narration`.
- **Logic:** Orez Books (based on Frappe Books) imports manual journals through a simple CSV structure where each transaction is a series of debit and credit rows.

### Orez Books Journal Entry Example:
| Date | Description | Account | Debit | Credit |
| :--- | :--- | :--- | :--- | :--- |
| 2025-04-10 | Client Name - Invoice #123 | Assets:IN:Bank:Current | 11700.00 | |
| 2025-04-10 | Client Name - Invoice #123 | Income:IN:Sales:Services | | 10000.00 |
| 2025-04-10 | Client Name - Invoice #123 | Liabilities:IN:GST:Output | | 1800.00 |
| 2025-04-10 | Client Name - Invoice #123 | Assets:IN:TDS:Receivable | 100.00 | |
