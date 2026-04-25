# src/features.py

import numpy as np
import pandas as pd


def feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # total regional sales
    df["Total_Regional_Sales"] = (
        df["NA_Sales"] +
        df["EU_Sales"] +
        df["JP_Sales"] +
        df["Other_Sales"]
    )

    # game age
    df["Game_Age"] = 2026 - df["Year"]

    # platform popularity
    df["Platform_Popularity"] = df.groupby("Platform")["Global_Sales"].transform("mean")

    # log target
    df["Log_Global_Sales"] = np.log1p(df["Global_Sales"])

    return df