from datetime import datetime

def generate_report(dataset_name, results):
    overall_success = all(r["success"] for r in results)

    return {
        "metadata": {
            "dataset": dataset_name,
            "timestamp": datetime.utcnow().isoformat(),
            "overall_success": overall_success
        },
        "results": results
    }
