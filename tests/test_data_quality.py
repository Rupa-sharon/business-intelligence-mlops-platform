
import pandas as pd

from data_pipeline.data_quality import generate_data_quality_report


def test_data_quality_report():
    df = pd.DataFrame({
        "InvoiceNo": ["536365", "536365", "C536366"],
        "StockCode": ["85123A", "85123A", "71053"],
        "Description": ["Product A", "Product A", None],
        "Quantity": [2, 2, -1],
        "UnitPrice": [5.0, 5.0, 3.0],
        "CustomerID": [17850, 17850, None]
    })

    report = generate_data_quality_report(df)

    assert report["total_records"] == 3
    assert report["duplicate_records"] == 1
    assert report["missing_customer_ids"] == 1
    assert report["missing_descriptions"] == 1
    assert report["invalid_quantities"] == 1
    assert report["invalid_prices"] == 0
    assert report["cancelled_transactions"] == 1
