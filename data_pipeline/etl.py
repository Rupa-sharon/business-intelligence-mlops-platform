
import pandas as pd

from data_pipeline.cleaning import clean_retail_data
from data_pipeline.validation import validate_sales_data
from sql.database import save_sales_data


def run_pipeline(
    input_file="Online Retail.xlsx",
    db_path="retail_business.db"
):
    """Run the complete retail data ETL pipeline."""

    print("Starting ETL pipeline...")

    # 1. Extract
    raw_data = pd.read_excel(input_file)
    print("Extracted records:", len(raw_data))

    # 2. Transform
    business_data, sales_data, customer_data = (
        clean_retail_data(raw_data)
    )
    print("Cleaned sales records:", len(sales_data))

    # 3. Validate
    validate_sales_data(sales_data)
    print("Data validation passed!")

    # 4. Load
    saved_records = save_sales_data(sales_data, db_path)
    print("Records loaded into database:", saved_records)

    print("ETL pipeline completed successfully!")

    return {
        "business_records": len(business_data),
        "sales_records": len(sales_data),
        "customer_records": len(customer_data),
        "database_records": saved_records
    }


if __name__ == "__main__":
    results = run_pipeline()
    print(results)
