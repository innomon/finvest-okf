#!/usr/bin/env python3
"""
OKF v0.2 Attester for CAGR (Compound Annual Growth Rate) Computation.
Takes an execution receipt and verifies if the result matches the sanctioned formula.
"""

import sys
import json
import math

def compute_cagr(beginning_value: float, ending_value: float, years: float) -> float:
    if beginning_value <= 0:
        raise ValueError("beginning_value must be greater than 0")
    if years <= 0:
        raise ValueError("years must be greater than 0")
    return (ending_value / beginning_value) ** (1.0 / years) - 1.0

def attest_receipt(receipt: dict) -> dict:
    params = receipt.get("parameters", {})
    claimed_result = receipt.get("result")
    
    beg = params.get("beginning_value")
    end = params.get("ending_value")
    yrs = params.get("years")
    
    if beg is None or end is None or yrs is None:
        return {"status": "FAIL", "reason": "Missing required parameters"}
        
    expected_result = compute_cagr(float(beg), float(end), float(yrs))
    
    if math.isclose(claimed_result, expected_result, rel_tol=1e-6, abs_tol=1e-6):
        return {
            "status": "PASS",
            "message": "Attestation successful. Claimed result matches sanctioned calculation.",
            "expected": expected_result,
            "actual": claimed_result
        }
    else:
        return {
            "status": "FAIL",
            "message": "Attestation failed. Result mismatch.",
            "expected": expected_result,
            "actual": claimed_result
        }

if __name__ == "__main__":
    sample_receipt = {
        "execution_id": "cagr-test-01",
        "parameters": {
            "beginning_value": 100.0,
            "ending_value": 207.36,
            "years": 4.0
        },
        "result": 0.20
    }
    verdict = attest_receipt(sample_receipt)
    print("CAGR Attestation Test Verdict:", json.dumps(verdict, indent=2))
    if verdict["status"] != "PASS":
        sys.exit(1)
