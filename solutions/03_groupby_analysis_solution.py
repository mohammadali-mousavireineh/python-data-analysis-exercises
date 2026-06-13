"""Solution 03: GroupBy Analysis."""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sales_sample.csv"


def main():
    df = pd.read_csv(DATA_PATH)
    df["total_revenue"] = df["units"] * df["unit_price"]

    revenue_by_region = df.groupby("region")["total_revenue"].sum().sort_values(ascending=False)
    revenue_by_product = df.groupby("product")["total_revenue"].sum().sort_values(ascending=False)
    revenue_by_salesperson = df.groupby("salesperson")["total_revenue"].sum().sort_values(ascending=False)

    print("Revenue by region:")
    print(revenue_by_region)

    print("\nRevenue by product:")
    print(revenue_by_product)

    print("\nTop salesperson:")
    print(revenue_by_salesperson.head(1))


if __name__ == "__main__":
    main()
