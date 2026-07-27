#!/usr/bin/env python3
"""
OKF v0.2 Attester for Sharpe Ratio Computation.
"""

import sys
import json
import math

def compute_sharpe_ratio(portfolio_return: float, risk_free_rate: float, portfolio_stdev: float) -> float:
    if portfolio_stdev <= 0:
        raise ValueError("portfolio_stdev must be > 0")
    return (portfolio_return - risk_free_rate) / portfolio_stdev

def attest_receipt(receipt: dict) -> dict:
    params = receipt.get("parameters", {})
    claimed_result = receipt.get("result")
    
    rp = float(params.get("portfolio_return", 0))
    rf = float(params.get("risk_free_rate", 0))
    sd = float(params.get("portfolio_stdev", 0))
    
    expected_result = compute_sharpe_ratio(rp, rf, sd)
    
    if math.isclose(claimed_result, expected_result, rel_tol=1e-6, abs_tol=1e-6):
        return {
            "status": "PASS",
            "message": "Attestation successful. Claimed Sharpe Ratio matches calculation.",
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
        "execution_id": "sharpe-test-01",
        "parameters": {
            "portfolio_return": 0.15,
            "risk_free_rate": 0.03,
            "portfolio_stdev": 0.08
        },
        "result": 1.50
    }
    verdict = attest_receipt(sample_receipt)
    print("Sharpe Attestation Test Verdict:", json.dumps(verdict, indent=2))
    if verdict["status"] != "PASS":
        sys.exit(1)
