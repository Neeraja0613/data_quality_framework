import json
import sys
from dq.runner import run_validation

if __name__ == "__main__":
    config_path = sys.argv[1]
    report = run_validation(config_path)
    print(json.dumps(report, indent=2))
