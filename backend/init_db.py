import sqlite3
from pathlib import Path

import pandas as pd

from backend.database import get_connection

CSV_PATH: Path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "sales_cleaned.csv"
)


def initialize_database() -> None:
    df = pd.read_csv(CSV_PATH)

    conn = get_connection()

    try:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS sales (
                    row_id INTEGER PRIMARY KEY,
                    order_id TEXT NOT NULL,
                    order_date TEXT NOT NULL,
                    product_id TEXT NOT NULL,
                    product_name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    sales REAL NOT NULL,
                    quantity INTEGER NOT NULL
                )
            """)

            conn.execute("DELETE FROM sales")

            conn.executemany("""
                INSERT INTO sales (
                    row_id, order_id, order_date,
                    product_id, product_name,
                    category, sales, quantity
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, df[[
                "row_id", "order_id", "order_date",
                "product_id", "product_name",
                "category", "sales", "quantity"
            ]].itertuples(index=False, name=None))

            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_category
                ON sales(category)
            """)

            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_order_date
                ON sales(order_date)
            """)

            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_product_id
                ON sales(product_id)
            """)

        print(f"Successfully imported {len(df)} rows.")

    finally:
        conn.close()


if __name__ == "__main__":
    initialize_database()
