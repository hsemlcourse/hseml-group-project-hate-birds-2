# src/data.py

import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()

    # Year
    df["Year"] = df["Year"].fillna(df["Year"].median())

    # Publisher
    df["Publisher"] = df["Publisher"].fillna("Unknown")

    # drop missing target
    df = df.dropna(subset=["Global_Sales"])

    return df