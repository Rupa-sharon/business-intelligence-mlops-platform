
import pandas as pd
import sqlite3

from data_pipeline.etl import run_pipeline


def test_etl_pipeline_creates_database(tmp_path):
    input_file = tmp_path / "sample.xlsx"
    db_path = tmp_path / "test_retail.db"

    sample_data = pd.DataFrame({
        "InvoiceNo": ["536365", "536366", "536367"],
        "StockCode": ["85123A", "71053", "84406B"],
        "Description": ["Product A", "Product B", "Product C"],
        "Quantity": [6, 2, 3],
        "InvoiceDate": pd.to_datetime([
            "2010-12-01",
            "2010-12-01",
            "2010-12-02"
        ]),
        "UnitPrice": [2.55, 3.40, 1.25],
        "CustomerID": [17850, 17850, 13047],
        "Country": ["United Kingdom"] * 3
    })

    sample_data.to_excel(input_file, index=False)

    results = run_pipeline(
        input_file=str(input_file),
        db_path=str(db_path)
    )

    assert results["business_records"] == 3
    assert results["sales_records"] == 3
    assert results["customer_records"] == 3
    assert results["database_records"] == 3

    connection = sqlite3.connect(db_path)
    count = connection.execute(
        "SELECT COUNT(*) FROM sales"
    ).fetchone()[0]
    connection.close()

    assert count == 3
