#!/usr/bin/env python3
"""
OKF v0.2 Attester for Damodaran Synthetic Credit Rating & Default Spread Computation.
"""

import sys
import json
import math

def compute_synthetic_rating(interest_coverage_ratio: float) -> dict:
    if interest_coverage_ratio > 8.5:
        return {"rating": "AAA", "default_spread": 0.0069}
    elif interest_coverage_ratio > 6.5:
        return {"rating": "AA", "default_spread": 0.0085}
    elif interest_coverage_ratio > 5.5:
        return {"rating": "A+", "default_spread": 0.0110}
    elif interest_coverage_ratio > 4.25:
        return {"rating": "A", "default_spread": 0.0125}
    elif interest_coverage_ratio > 3.0:
        return {"rating": "BBB", "default_spread": 0.0175}
    elif interest_coverage_ratio > 2.0:
        return {"rating": "BB", "default_spread": 0.0250}
    elif interest_coverage_ratio > 1.5:
        return {"rating": "B+", "default_spread": 0.0325}
    elif interest_coverage_ratio > 1.0:
        return {"rating": "B", "default_spread": 0.0400}
    else:
        return {"rating": "CCC/D", "default_spread": 0.0800}

def attest_receipt(receipt: dict) -> dict:
    params = receipt.get("parameters", {})
    claimed_result = receipt.get("result", {})
    
    icr = float(params.get("interest_coverage_ratio", 0))
    expected_result = compute_synthetic_rating(icr)
    
    claimed_rating = claimed_result.get("rating")
    claimed_spread = float(claimed_result.get("default_spread", 0))
    
    if claimed_rating == expected_result["rating"] and math.isclose(claimed_spread, expected_result["default_spread"], rel_tol=1e-5, abs_tol=1e-5):
        return {
            "status": "PASS",
            "message": "Attestation successful. Synthetic rating and default spread match Damodaran calculation.",
            "expected": expected_result,
            "actual": claimed_result
        }
    else:
        return {
            "status": "FAIL",
            "message": "Attestation failed. Mismatch in synthetic rating or default spread.",
            "expected": expected_result,
            "actual": claimed_result
        }

if __name__ == "__main__":
    sample_receipt = {
        "execution_id": "rating-test-01",
        "parameters": {
            "interest_coverage_ratio": 4.8
        },
        "result": {
            "rating": "A",
            "default_spread": 0.0125
        }
    }
    verdict = attest_receipt(sample_receipt)
    print("Synthetic Rating Attestation Test Verdict:", json.dumps(verdict, indent=2))
    if verdict["status"] != "PASS":
        sys.exit(1)
