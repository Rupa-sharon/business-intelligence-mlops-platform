
import pandas as pd
import pytest

from data_pipeline.validation import validate_sales_data


@pytest.fixture
def valid_sales_data():
    return pd.DataFrame({
        "InvoiceNo": ["536365", "536366"],
        "StockCode": ["85123A", "71053"],
        "Quantity": [6, 2],
        "UnitPrice": [2.55, 3.40],
        "InvoiceDate": pd.to_datetime([
            "2010-12-01",
            "2010-12-01"
        ]),
        "Revenue": [15.30, 6.80]
    })


def test_valid_sales_data_passes(valid_sales_data):
    assert validate_sales_data(valid_sales_data) is True


def test_missing_required_column_fails(valid_sales_data):
    data = valid_sales_data.drop(columns=["Revenue"])

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_sales_data(data)


def test_missing_values_fail(valid_sales_data):
    data = valid_sales_data.copy()
    data.loc[0, "UnitPrice"] = None

    with pytest.raises(ValueError, match="Missing values"):
        validate_sales_data(data)


def test_invalid_quantity_fails(valid_sales_data):
    data = valid_sales_data.copy()
    data.loc[0, "Quantity"] = -5

    with pytest.raises(ValueError, match="Invalid quantities"):
        validate_sales_data(data)


def test_invalid_price_fails(valid_sales_data):
    data = valid_sales_data.copy()
    data.loc[0, "UnitPrice"] = 0

    with pytest.raises(ValueError, match="Invalid unit prices"):
        validate_sales_data(data)


def test_incorrect_revenue_fails(valid_sales_data):
    data = valid_sales_data.copy()
    data.loc[0, "Revenue"] = 100

    with pytest.raises(ValueError, match="Revenue calculation mismatch"):
        validate_sales_data(data)


def test_empty_dataset_fails(valid_sales_data):
    data = valid_sales_data.iloc[0:0]

    with pytest.raises(ValueError, match="Sales dataset is empty"):
        validate_sales_data(data)
