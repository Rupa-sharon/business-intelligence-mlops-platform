
import pandas as pd


def clean_retail_data(df):
    """
    Clean Online Retail transaction data.

    Returns:
        business_data: Deduplicated records with descriptions.
        sales_data: Valid positive sales transactions.
        customer_data: Sales transactions with CustomerID.
    """

    data = df.copy()

    # Remove exact duplicate records
    data = data.drop_duplicates()

    # Standardize text fields
    data["InvoiceNo"] = data["InvoiceNo"].astype(str).str.strip()
    data["StockCode"] = data["StockCode"].astype(str).str.strip()
    data["Description"] = data["Description"].str.strip()
    data["Country"] = data["Country"].str.strip()

    # Remove records without product descriptions
    data = data.dropna(subset=["Description"])

    # Identify cancelled invoices
    data["IsCancelled"] = data["InvoiceNo"].str.startswith("C")

    # Calculate transaction revenue
    data["Revenue"] = data["Quantity"] * data["UnitPrice"]

    # Keep all remaining records for business analysis
    business_data = data.copy()

    # Filter valid positive sales
    sales_data = data[
        (~data["IsCancelled"])
        & (data["Quantity"] > 0)
        & (data["UnitPrice"] > 0)
    ].copy()

    # Keep records with customer IDs for customer analysis
    customer_data = sales_data.dropna(
        subset=["CustomerID"]
    ).copy()

    return business_data, sales_data, customer_data
