
import os
import json
import pandas as pd
from datetime import datetime, timezone

from machine_learning.customer_segmentation import (
    calculate_rfm,
    load_model
)


def monitor_model():

    print("Starting Model Monitoring...")

    # 1. Load customer data
    rfm_data = calculate_rfm()

    # 2. Load saved model and scaler
    model, scaler = load_model()

    # 3. Prepare customer features
    features = rfm_data[
        ["Recency", "Frequency", "Monetary"]
    ]

    scaled_features = scaler.transform(features)

    # 4. Generate predictions
    predictions = model.predict(scaled_features)

    rfm_data["Cluster"] = predictions

    # 5. Assign business segment names
    segment_names = {
        0: "Regular Customers",
        1: "At-Risk Customers",
        2: "VIP Customers",
        3: "Loyal Customers"
    }

    rfm_data["Segment"] = rfm_data["Cluster"].map(
        segment_names
    )

    # 6. Monitor customer distribution
    segment_counts = (
        rfm_data["Segment"]
        .value_counts()
        .to_dict()
    )

    # 7. Calculate monitoring metrics
    monitoring_report = {
        "monitoring_time": datetime.now(timezone.utc).isoformat(),
        "total_customers": int(len(rfm_data)),
        "number_of_clusters": int(len(set(predictions))),
        "segment_distribution": {
            str(key): int(value)
            for key, value in segment_counts.items()
        },
        "average_recency": round(
            float(rfm_data["Recency"].mean()), 2
        ),
        "average_frequency": round(
            float(rfm_data["Frequency"].mean()), 2
        ),
        "average_monetary": round(
            float(rfm_data["Monetary"].mean()), 2
        )
    }

    # 8. Save monitoring report
    os.makedirs("mlops/reports", exist_ok=True)

    report_path = "mlops/reports/monitoring_report.json"

    with open(report_path, "w") as file:
        json.dump(monitoring_report, file, indent=4)

    # 9. Display results
    print("\nModel Monitoring Completed!")

    print("\nCustomer Count:", len(rfm_data))

    print("\nSegment Distribution:")
    print(rfm_data["Segment"].value_counts())

    print("\nMonitoring Report:")
    print(json.dumps(monitoring_report, indent=4))

    print("\nReport saved to:", report_path)

    return monitoring_report


if __name__ == "__main__":
    monitor_model()
