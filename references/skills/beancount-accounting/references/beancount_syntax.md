---
type: Reference
title: "Beancount Syntax"
description: "Reference document for skill usage."
status: stable
---

# Beancount Syntax Guide

Beancount uses a simple, plain-text format for double-entry accounting.

## Basic Syntax

### Transaction
```beancount
YYYY-MM-DD * "Payee" "Narration"
    Account:Name    Amount CURRENCY
    Account:Other   -Amount CURRENCY
```

### Account Opening
```beancount
YYYY-MM-DD open Account:Name
```

### Options
```beancount
option "title" "Company Name"
option "operating_currency" "INR"
```

### Includes
```beancount
include "accounts.beancount"
include "opening-balances.beancount"
```

## Chart of Accounts Structure
- `Assets`: Cash, Bank, Receivables, Fixed Assets.
- `Liabilities`: Payables, GST Output, Loans.
- `Equity`: Capital, Retained Earnings, Opening Balances.
- `Income`: Sales, Interest, Fees.
- `Expenses`: Rent, Salaries, Cloud Services, Travel.

## Common India-Specific Examples

### Sales with GST & TDS
```beancount
2025-04-10 * "Client Name" "Invoice #123"
    Income:IN:Sales:Services            -10000.00 INR
    Liabilities:IN:GST:Output             -1800.00 INR
    Assets:IN:TDS:Receivable                100.00 INR
    Assets:IN:Bank:Current                11700.00 INR
```

### Bank Transaction (Payment)
```beancount
2025-04-15 * "Amazon Web Services" "Cloud Hosting"
    Expenses:IN:Software:Cloud               850.00 INR
    Assets:IN:Bank:Current                  -850.00 INR
```
