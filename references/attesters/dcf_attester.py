#!/usr/bin/env python3
"""
OKF v0.2 Attester for Multi-Period DCF Enterprise Valuation.
"""

import sys
import json
import math

def compute_dcf_valuation(cash_flows: list[float], discount_rate: float, terminal_growth_rate: float) -> float:
    if discount_rate <= terminal_growth_rate:
        raise ValueError("discount_rate must be > terminal_growth_rate")
    pv_cash_flows = sum(cf / ((1.0 + discount_rate) ** (t + 1)) for t, cf in enumerate(cash_flows))
    terminal_cf = cash_flows[-1] * (1.0 + terminal_growth_rate)
    terminal_value = terminal_cf / (discount_rate - terminal_growth_rate)
    pv_terminal_value = terminal_value / ((1.0 + discount_rate) ** len(cash_flows))
    return pv_cash_flows + pv_terminal_value

def attest_receipt(receipt: dict) -> dict:
    params = receipt.get("parameters", {})
    claimed_result = receipt.get("result")
    
    cfs = [float(x) for x in params.get("cash_flows", [])]
    r = float(params.get("discount_rate", 0))
    g = float(params.get("terminal_growth_rate", 0))
    
    expected_result = compute_dcf_valuation(cfs, r, g)
    
    if math.isclose(claimed_result, expected_result, rel_tol=1e-5, abs_tol=1e-5):
        return {
            "status": "PASS",
            "message": "Attestation successful. Claimed DCF Valuation matches calculation.",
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
        "execution_id": "dcf-test-01",
        "parameters": {
            "cash_flows": [100.0, 110.0, 121.0, 133.1, 146.41],
            "discount_rate": 0.10,
            "terminal_growth_rate": 0.03
        },
        "result": 1792.20779
    }
    verdict = attest_receipt(sample_receipt)
    print("DCF Attestation Test Verdict:", json.dumps(verdict, indent=2))
    if verdict["status"] != "PASS":
        sys.exit(1)
