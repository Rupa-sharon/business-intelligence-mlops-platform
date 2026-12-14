
import sqlite3
import pandas as pd


def create_connection(db_path="retail_business.db"):
    """Create and return a SQLite database connection."""
    return sqlite3.connect(db_path)


def save_sales_data(df, db_path="retail_business.db"):
    """Save cleaned sales data into the SQLite database."""
    connection = create_connection(db_path)

    try:
        df.to_sql(
            "sales",
            connection,
            if_exists="replace",
            index=False
        )
        return len(df)
    finally:
        connection.close()


def load_sales_data(db_path="retail_business.db"):
    """Load sales records from the SQLite database."""
    connection = create_connection(db_path)

    try:
        return pd.read_sql_query("SELECT * FROM sales", connection)
    finally:
        connection.close()
