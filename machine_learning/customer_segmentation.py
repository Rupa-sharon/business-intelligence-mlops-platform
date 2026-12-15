
import pandas as pd
import sqlite3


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


if __name__ == "__main__":
    rfm_data = calculate_rfm()

    print("Customer RFM Analysis")
    print(rfm_data.head())

    print("\nTotal customers:", len(rfm_data))
