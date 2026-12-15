
import mlflow
import mlflow.sklearn

from sklearn.metrics import silhouette_score

from machine_learning.customer_segmentation import (
    calculate_rfm,
    perform_clustering
)


def run_experiment():

    # Set up MLflow experiment
    mlflow.set_experiment("Customer Segmentation")

    # Calculate customer RFM data
    rfm_data = calculate_rfm()

    # Select model features
    features = rfm_data[
        ["Recency", "Frequency", "Monetary"]
    ]

    # Start MLflow experiment run
    with mlflow.start_run() as run:

        # Train K-Means model
        clustered_data, model, scaler = perform_clustering(
            rfm_data,
            n_clusters=4
        )

        # Scale features for evaluation
        scaled_features = scaler.transform(features)

        # Calculate performance metrics
        silhouette = silhouette_score(
            scaled_features,
            clustered_data["Cluster"]
        )

        # Log parameters
        mlflow.log_param("algorithm", "KMeans")
        mlflow.log_param("n_clusters", 4)
        mlflow.log_param("random_state", 42)
        mlflow.log_param(
            "features",
            "Recency, Frequency, Monetary"
        )

        # Log metrics
        mlflow.log_metric(
            "inertia",
            float(model.inertia_)
        )

        mlflow.log_metric(
            "silhouette_score",
            float(silhouette)
        )

        mlflow.log_metric(
            "total_customers",
            len(clustered_data)
        )

        # Log trained model
        mlflow.sklearn.log_model(
            model,
            artifact_path="kmeans_model"
        )

        # Log scaler
        mlflow.sklearn.log_model(
            scaler,
            artifact_path="scaler"
        )

        print("MLflow experiment completed!")
        print("Run ID:", run.info.run_id)
        print("Customers:", len(clustered_data))
        print("Clusters:", model.n_clusters)
        print("Silhouette Score:", round(silhouette, 4))
        print("Inertia:", round(model.inertia_, 2))


if __name__ == "__main__":
    run_experiment()
