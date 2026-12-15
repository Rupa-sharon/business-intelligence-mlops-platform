import sqlite3
import pandas as pd

from sql.metrics import (
    get_business_metrics,
    get_top_products,
    get_top_countries,
    get_monthly_revenue
)


def create_test_database(db_path):
    connection = sqlite3.connect(db_path)

    sample_data = pd.DataFrame({
        "InvoiceNo": ["1001", "1001", "1002", "1003"],
        "StockCode": ["A", "B", "A", "C"],
        "Description": [
            "Product A",
            "Product B",
            "Product A",
            "Product C"
        ],
        "Quantity": [2, 3, 1, 4],
        "UnitPrice": [10, 20, 10, 5],
        "CustomerID": [101, 101, 102, 103],
        "Country": [
            "United Kingdom",
            "United Kingdom",
            "Germany",
            "France"
        ],
        "InvoiceDate": [
            "2011-01-05",
            "2011-01-05",
            "2011-02-10",
            "2011-02-15"
        ],
        "Revenue": [20, 60, 10, 20]
    })

    sample_data.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()


def test_business_metrics(tmp_path):
    db_path = str(tmp_path / "test.db")
    create_test_database(db_path)

    result = get_business_metrics(db_path)

    assert result.iloc[0]["total_revenue"] == 110
    assert result.iloc[0]["total_orders"] == 3
    assert result.iloc[0]["total_customers"] == 3


def test_top_products(tmp_path):
    db_path = str(tmp_path / "test.db")
    create_test_database(db_path)

    result = get_top_products(db_path)

    assert result.iloc[0]["Description"] == "Product A"
    assert result.iloc[0]["total_revenue"] == 60


def test_top_countries(tmp_path):
    db_path = str(tmp_path / "test.db")
    create_test_database(db_path)

    result = get_top_countries(db_path)

    assert result.iloc[0]["Country"] == "United Kingdom"


def test_monthly_revenue(tmp_path):
    db_path = str(tmp_path / "test.db")
    create_test_database(db_path)

    result = get_monthly_revenue(db_path)

    assert len(result) == 2
    assert result.iloc[0]["month"] == "2011-01"
    assert result.iloc[0]["monthly_revenue"] == 80
    assert result.iloc[1]["monthly_revenue"] == 30
