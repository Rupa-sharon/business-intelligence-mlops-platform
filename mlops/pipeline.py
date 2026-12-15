
import os

from data_pipeline.etl import run_pipeline
from machine_learning.customer_segmentation import (
    calculate_rfm,
    perform_clustering,
    save_model
)
from mlops.experiment_tracking import run_experiment
from mlops.model_monitoring import monitor_model
from mlops.baseline import create_baseline
from mlops.drift_detection import detect_data_drift


def run_mlops_pipeline():

    print("\n================================")
    print("STARTING AUTOMATED MLOPS PIPELINE")
    print("================================\n")

    # Step 1: Run ETL
    print("\nSTEP 1: DATA PIPELINE")
    etl_results = run_pipeline()

    # Step 2: Train customer segmentation model
    print("\nSTEP 2: MODEL TRAINING")

    rfm_data = calculate_rfm()

    clustered_data, model, scaler = perform_clustering(
        rfm_data,
        n_clusters=4
    )

    save_model(model, scaler)

    print("Customer segmentation model trained!")

    # Step 3: Track experiment
    print("\nSTEP 3: EXPERIMENT TRACKING")
    run_experiment()

    # Step 4: Check permanent baseline
    print("\nSTEP 4: BASELINE CHECK")

    baseline_path = "mlops/reports/baseline.json"

    if not os.path.exists(baseline_path):
        raise FileNotFoundError(
            "Baseline not found! Please restore the committed "
            "baseline.json before running the pipeline."
        )

    print("Permanent baseline found.")
    print("Original baseline will be preserved.")

    # Step 5: Model monitoring
    print("\nSTEP 5: MODEL MONITORING")
    monitoring_results = monitor_model()

    # Step 6: Data drift detection
    print("\nSTEP 6: DATA DRIFT DETECTION")
    drift_results = detect_data_drift(
        baseline_path=baseline_path
    )

    print("\n================================")
    print("MLOPS PIPELINE COMPLETED")
    print("================================")

    return {
        "etl": etl_results,
        "customers_monitored": monitoring_results[
            "total_customers"
        ],
        "drift_results": drift_results
    }


if __name__ == "__main__":

    results = run_mlops_pipeline()

    print("\nFINAL PIPELINE RESULTS:")
    print(results)
