
import os
import json
from datetime import datetime, timezone

from machine_learning.customer_segmentation import calculate_rfm


def create_baseline():

    print("Creating customer data baseline...")

    # 1. Load customer RFM data
    rfm_data = calculate_rfm()

    features = ["Recency", "Frequency", "Monetary"]

    # 2. Calculate baseline statistics
    baseline = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "total_customers": int(len(rfm_data)),
        "features": {}
    }

    for feature in features:

        baseline["features"][feature] = {
            "mean": round(float(rfm_data[feature].mean()), 4),
            "std": round(float(rfm_data[feature].std()), 4),
            "min": round(float(rfm_data[feature].min()), 4),
            "max": round(float(rfm_data[feature].max()), 4)
        }

    # 3. Save baseline statistics
    os.makedirs("mlops/reports", exist_ok=True)

    baseline_path = "mlops/reports/baseline.json"

    with open(baseline_path, "w") as file:
        json.dump(baseline, file, indent=4)

    # 4. Display results
    print("\nBaseline created successfully!")

    print("Customers:", baseline["total_customers"])

    print("\nBaseline Statistics:")

    for feature, stats in baseline["features"].items():
        print(f"\n{feature}:")
        print(stats)

    print("\nBaseline saved to:", baseline_path)

    return baseline


if __name__ == "__main__":
    create_baseline()
