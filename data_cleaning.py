"""Clean and prepare sales data for the analytics dashboard."""
from pathlib import Path

import pandas as pd


def clean_data(input_path: Path, output_path: Path) -> pd.DataFrame:
    """Clean the raw sales dataset and save the cleaned data."""

    df: pd.DataFrame = pd.read_csv(
        input_path, encoding="utf-8-sig"
    )

    print(f"Original rows: {len(df)}")

    df = df.drop_duplicates()

    columns: list[str] = [
        "Row ID",
        "Order ID",
        "Order Date",
        "Product ID",
        "Product Name",
        "Category",
        "Sales",
        "Quantity",
    ]

    df = df[columns].copy()

    df.columns = pd.Index([
        "row_id",
        "order_id",
        "order_date",
        "product_id",
        "product_name",
        "category",
        "sales",
        "quantity",
    ])

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        format="%m/%d/%Y",
        errors="coerce",
    ).dt.strftime("%Y-%m-%d")

    df["sales"] = pd.to_numeric(
        df["sales"], errors="coerce"
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )

    df = df.dropna()

    df = df[
        (df["sales"] >= 0) &
        (df["quantity"] > 0) &
        (df["quantity"] % 1 == 0)
    ].copy()

    df["quantity"] = df["quantity"].astype(int)

    output_path.parent.mkdir(
        parents=True, exist_ok=True
    )

    df.to_csv(output_path, index=False)

    print(f"Cleaned rows: {len(df)}")
    print(f"Cleaned data saved to: {output_path}")

    return df


def main() -> None:
    """Run the data cleaning process."""
    input_path: Path = Path("data/sales.csv")
    output_path: Path = Path("data/sales_cleaned.csv")

    clean_data(input_path, output_path)


if __name__ == "__main__":
    main()
