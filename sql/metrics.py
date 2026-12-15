import sqlite3
import pandas as pd


def get_business_metrics(db_path="retail_business.db"):
    """Calculate key business performance metrics."""

    connection = sqlite3.connect(db_path)

    try:
        query = """
        SELECT
            ROUND(SUM(Revenue), 2) AS total_revenue,
            COUNT(DISTINCT InvoiceNo) AS total_orders,
            COUNT(DISTINCT CustomerID) AS total_customers,
            ROUND(
                SUM(Revenue) * 1.0 /
                COUNT(DISTINCT InvoiceNo), 2
            ) AS average_order_value
        FROM sales;
        """

        result = pd.read_sql_query(query, connection)
        return result

    finally:
        connection.close()


def get_top_products(db_path="retail_business.db", limit=10):
    """Find products with the highest revenue."""

    connection = sqlite3.connect(db_path)

    try:
        query = """
        SELECT
            Description,
            SUM(Quantity) AS total_quantity,
            ROUND(SUM(Revenue), 2) AS total_revenue
        FROM sales
        GROUP BY Description
        ORDER BY total_revenue DESC
        LIMIT ?;
        """

        return pd.read_sql_query(
            query, connection, params=(limit,)
        )

    finally:
        connection.close()


def get_top_countries(db_path="retail_business.db", limit=10):
    """Find countries with the highest revenue."""

    connection = sqlite3.connect(db_path)

    try:
        query = """
        SELECT
            Country,
            ROUND(SUM(Revenue), 2) AS total_revenue
        FROM sales
        GROUP BY Country
        ORDER BY total_revenue DESC
        LIMIT ?;
        """

        return pd.read_sql_query(
            query, connection, params=(limit,)
        )

    finally:
        connection.close()


def get_monthly_revenue(db_path="retail_business.db"):
    """Calculate monthly revenue trends."""

    connection = sqlite3.connect(db_path)

    try:
        query = """
        SELECT
            strftime('%Y-%m', InvoiceDate) AS month,
            ROUND(SUM(Revenue), 2) AS monthly_revenue
        FROM sales
        GROUP BY month
        ORDER BY month;
        """

        return pd.read_sql_query(query, connection)

    finally:
        connection.close()
