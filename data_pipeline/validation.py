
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

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df.empty:
        raise ValueError("Sales dataset is empty")

    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError(
            "Missing values found in required columns"
        )

    if (df["Quantity"] <= 0).any():
        raise ValueError("Invalid quantities found")

    if (df["UnitPrice"] <= 0).any():
        raise ValueError("Invalid unit prices found")

    expected_revenue = df["Quantity"] * df["UnitPrice"]

    if not np.allclose(
        expected_revenue,
        df["Revenue"],
        rtol=1e-9,
        atol=1e-9
    ):
        raise ValueError("Revenue calculation mismatch")

    return True
