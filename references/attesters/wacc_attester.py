#!/usr/bin/env python3
"""
OKF v0.2 Attester for WACC (Weighted Average Cost of Capital) Computation.
"""

import sys
import json
import math

def compute_wacc(equity_value: float, debt_value: float, cost_of_equity: float, cost_of_debt: float, tax_rate: float) -> float:
    total_capital = equity_value + debt_value
    if total_capital <= 0:
        raise ValueError("Total capital must be > 0")
    w_e = equity_value / total_capital
    w_d = debt_value / total_capital
    return (w_e * cost_of_equity) + (w_d * cost_of_debt * (1.0 - tax_rate))

def attest_receipt(receipt: dict) -> dict:
    params = receipt.get("parameters", {})
    claimed_result = receipt.get("result")
    
    eq = float(params.get("equity_value", 0))
    dbt = float(params.get("debt_value", 0))
    ke = float(params.get("cost_of_equity", 0))
    kd = float(params.get("cost_of_debt", 0))
    t = float(params.get("tax_rate", 0))
    
    expected_result = compute_wacc(eq, dbt, ke, kd, t)
    
    if math.isclose(claimed_result, expected_result, rel_tol=1e-6, abs_tol=1e-6):
        return {
            "status": "PASS",
            "message": "Attestation successful. Claimed WACC matches sanctioned formula.",
            "expected": expected_result,
            "actual": claimed_result
        }
    else:
        return {
            "status": "FAIL",
            "message": "Attestation failed. WACC result mismatch.",
            "expected": expected_result,
            "actual": claimed_result
        }

if __name__ == "__main__":
    sample_receipt = {
        "execution_id": "wacc-test-01",
        "parameters": {
            "equity_value": 700.0,
            "debt_value": 300.0,
            "cost_of_equity": 0.10,
            "cost_of_debt": 0.05,
            "tax_rate": 0.20
        },
        "result": 0.082
    }
    verdict = attest_receipt(sample_receipt)
    print("WACC Attestation Test Verdict:", json.dumps(verdict, indent=2))
    if verdict["status"] != "PASS":
        sys.exit(1)
