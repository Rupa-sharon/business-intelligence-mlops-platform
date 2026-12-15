
import pandas as pd
import sqlite3
import os
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


def calculate_rfm(db_path="retail_business.db"):
    """Calculate Recency, Frequency and Monetary values."""

    connection = sqlite3.connect(db_path)

    try:
        query = """
        SELECT
            CustomerID,
            InvoiceNo,
            InvoiceDate,
            Revenue
        FROM sales
        WHERE CustomerID IS NOT NULL
        """

        df = pd.read_sql_query(query, connection)

    finally:
        connection.close()

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

    rfm = df.groupby("CustomerID").agg(
        Recency=("InvoiceDate", lambda x: (snapshot_date - x.max()).days),
        Frequency=("InvoiceNo", "nunique"),
        Monetary=("Revenue", "sum")
    )

    return rfm.reset_index()


def perform_clustering(rfm_data, n_clusters=4):
    """Scale RFM data and perform K-Means clustering."""

    features = rfm_data[
        ["Recency", "Frequency", "Monetary"]
    ].copy()

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    rfm_data = rfm_data.copy()

    rfm_data["Cluster"] = model.fit_predict(scaled_features)

    segment_names = {
        0: "Regular Customers",
        1: "At-Risk Customers",
        2: "VIP Customers",
        3: "Loyal Customers"
    }

    rfm_data["Segment"] = rfm_data["Cluster"].map(segment_names)

    return rfm_data, model, scaler


def save_model(model, scaler, model_dir="machine_learning/models"):
    """Save the trained model and scaler."""

    os.makedirs(model_dir, exist_ok=True)

    joblib.dump(
        model,
        os.path.join(model_dir, "kmeans_model.pkl")
    )

    joblib.dump(
        scaler,
        os.path.join(model_dir, "scaler.pkl")
    )

    print("Model and scaler saved successfully!")


def load_model(model_dir="machine_learning/models"):
    """Load the saved K-Means model and scaler."""

    model = joblib.load(
        os.path.join(model_dir, "kmeans_model.pkl")
    )

    scaler = joblib.load(
        os.path.join(model_dir, "scaler.pkl")
    )

    print("Model and scaler loaded successfully!")

    return model, scaler


if __name__ == "__main__":

    rfm_data = calculate_rfm()

    clustered_data, model, scaler = perform_clustering(
        rfm_data,
        n_clusters=4
    )

    save_model(model, scaler)

    print("\nCustomer Segment Summary")

    print(
        clustered_data.groupby("Segment").agg(
            Customer_Count=("CustomerID", "count"),
            Avg_Recency=("Recency", "mean"),
            Avg_Frequency=("Frequency", "mean"),
            Avg_Monetary=("Monetary", "mean")
        ).round(2)
    )
