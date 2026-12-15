import numpy as np
REQUIRED_COLUMNS = [
    "InvoiceNo",
    "StockCode",
    "Quantity",
    "UnitPrice",
    "InvoiceDate",
    "Revenue"
]


def validate_sales_data(df):
    """Check the quality of cleaned sales data."""

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Check whether the dataset is empty
    if df.empty:
        raise ValueError("Sales dataset is empty")

    # Check missing values in required columns
    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError(
            "Missing values found in required columns"
        )

    # Check positive quantities
    if (df["Quantity"] <= 0).any():
        raise ValueError("Invalid quantities found")

    # Check positive unit prices
    if (df["UnitPrice"] <= 0).any():
        raise ValueError("Invalid unit prices found")

    # Check revenue calculation
    expected_revenue = df["Quantity"] * df["UnitPrice"]
    if not np.allclose(
    expected_revenue,
    df["Revenue"],
    rtol=1e-9,
    atol=1e-9
):
    raise ValueError("Revenue calculation mismatch")
    

    return True
