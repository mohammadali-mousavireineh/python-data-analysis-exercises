"""Solution 02: Cleaning Missing Values."""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "students_sample.csv"


def main():
    df = pd.read_csv(DATA_PATH)

    print("Missing values before cleaning:")
    print(df.isna().sum())

    df["age"] = df["age"].fillna(df["age"].mean())
    df["score"] = df["score"].fillna(df["score"].mean())

    print("\nMissing values after cleaning:")
    print(df.isna().sum())

    print("\nCleaned dataset:")
    print(df)


if __name__ == "__main__":
    main()
