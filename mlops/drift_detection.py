
import json
import pandas as pd

from machine_learning.customer_segmentation import calculate_rfm


def detect_data_drift(
    baseline_path="mlops/reports/baseline.json",
    threshold=0.20
):
    print("Starting Data Drift Detection...")

    # 1. Load baseline statistics
    with open(baseline_path, "r") as file:
        baseline = json.load(file)

    # 2. Load current customer data
    current_data = calculate_rfm()

    features = ["Recency", "Frequency", "Monetary"]

    drift_results = {}

    # 3. Compare current statistics with baseline
    for feature in features:

        baseline_mean = baseline["features"][feature]["mean"]
        current_mean = float(current_data[feature].mean())

        if baseline_mean == 0:
            drift_percentage = 0.0
        else:
            drift_percentage = (
                abs(current_mean - baseline_mean)
                / abs(baseline_mean)
            ) * 100

        drift_detected = drift_percentage > threshold * 100

        drift_results[feature] = {
            "baseline_mean": round(baseline_mean, 4),
            "current_mean": round(current_mean, 4),
            "drift_percentage": round(drift_percentage, 2),
            "drift_detected": drift_detected
        }

    # 4. Display results
    print("\nData Drift Detection Results")

    for feature, result in drift_results.items():

        status = (
            "DRIFT DETECTED"
            if result["drift_detected"]
            else "No significant drift"
        )

        print(f"\n{feature}:")
        print("Baseline Mean:", result["baseline_mean"])
        print("Current Mean:", result["current_mean"])
        print("Drift:", str(result["drift_percentage"]) + "%")
        print("Status:", status)

    # 5. Overall result
    any_drift = any(
        result["drift_detected"]
        for result in drift_results.values()
    )

    print("\nOverall Status:",
          "DRIFT DETECTED" if any_drift else "NO SIGNIFICANT DRIFT")

    return drift_results


if __name__ == "__main__":
    detect_data_drift()
