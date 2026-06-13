"""Solution 01: Pandas Basics."""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sales_sample.csv"


def main():
    df = pd.read_csv(DATA_PATH)

    print("First 5 rows:")
    print(df.head())

    print("\nDataset information:")
    print(df.info())

    df["total_revenue"] = df["units"] * df["unit_price"]

    print("\nSelected columns:")
    print(df[["order_id", "product", "units", "unit_price", "total_revenue"]])


if __name__ == "__main__":
    main()
