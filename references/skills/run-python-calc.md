---
type: Skill
title: Run Python Financial Computation
description: Skill specification for running Python financial computations and returning valid receipts for OKF attestation.
status: stable
---

# Skill: Run Python Financial Computation

Execution skill for executing sanctioned Python computations and returning valid receipts for OKF attestation.

## Receipt Schema

Executors following this skill MUST return a JSON receipt object structured as follows:

```json
{
  "execution_id": "exec-20260727-001",
  "computation_name": "<name>",
  "parameters": {
    "key": "value"
  },
  "result": 0.0,
  "executed_at": "2026-07-27T00:00:00Z"
}
```

## Attestation

Consumer attesters pass this receipt to the designated Python script in `references/attesters/` to confirm that the computation result matches the binding of sanctioned parameters without improvising logic or altering parameters.
