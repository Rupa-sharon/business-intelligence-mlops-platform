
import pandas as pd

from data_pipeline.cleaning import clean_retail_data


def sample_data():
    return pd.DataFrame({
        "InvoiceNo": ["1001", "1001", "C1002", "1003", "1004"],
        "StockCode": ["A", "A", "B", "C", "D"],
        "Description": [
            "Product A",
            "Product A",
            "Product B",
            "Product C",
            "Product D"
        ],
        "Quantity": [2, 2, -1, 3, 4],
        "InvoiceDate": pd.to_datetime([
            "2011-01-01",
            "2011-01-01",
            "2011-01-02",
            "2011-01-03",
            "2011-01-04"
        ]),
        "UnitPrice": [10.0, 10.0, 5.0, 0.0, 8.0],
        "CustomerID": [101, 101, 102, None, 104],
        "Country": [
            "UK", "UK", "UK", "UK", "UK"
        ]
    })


def test_duplicates_are_removed():
    df = sample_data()

    business_data, _, _ = clean_retail_data(df)

    assert business_data.duplicated().sum() == 0
    assert len(business_data) == 4


def test_invalid_sales_are_excluded():
    df = sample_data()

    _, sales_data, _ = clean_retail_data(df)

    assert len(sales_data) == 1
    assert (sales_data["Quantity"] > 0).all()
    assert (sales_data["UnitPrice"] > 0).all()
    assert not sales_data["IsCancelled"].any()


def test_customer_data_has_no_missing_ids():
    df = sample_data()

    _, _, customer_data = clean_retail_data(df)

    assert customer_data["CustomerID"].isna().sum() == 0


def test_revenue_is_calculated_correctly():
    df = sample_data()

    _, sales_data, _ = clean_retail_data(df)

    assert sales_data.iloc[0]["Revenue"] == 32.0
