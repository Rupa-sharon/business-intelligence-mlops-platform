
def generate_data_quality_report(df):
    """Generate a data quality report for retail data."""

    report = {
        "total_records": len(df),
        "duplicate_records": int(df.duplicated().sum()),
        "missing_customer_ids": int(
            df["CustomerID"].isnull().sum()
        ),
        "missing_descriptions": int(
            df["Description"].isnull().sum()
        ),
        "invalid_quantities": int(
            (df["Quantity"] <= 0).sum()
        ),
        "invalid_prices": int(
            (df["UnitPrice"] <= 0).sum()
        ),
        "cancelled_transactions": int(
            df["InvoiceNo"].astype(str).str.startswith("C").sum()
        )
    }

    return report
