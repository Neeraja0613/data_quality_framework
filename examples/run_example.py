import sys
import os
import json

# Add project root to PYTHONPATH
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from dq.runner import run_validation

if __name__ == "__main__":
    report = run_validation("examples/expectation_suite.yaml")

    with open("examples/sample_report.json", "w") as f:
        json.dump(report, f, indent=2)

    print("Validation completed. Report saved to examples/sample_report.json")
