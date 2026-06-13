"""Solution 04: Basic Visualization."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sales_sample.csv"


def main():
    df = pd.read_csv(DATA_PATH)
    df["total_revenue"] = df["units"] * df["unit_price"]

    revenue_by_product = df.groupby("product")["total_revenue"].sum().sort_values(ascending=False)

    revenue_by_product.plot(kind="bar")
    plt.title("Total Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Total Revenue")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
