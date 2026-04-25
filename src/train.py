# src/train.py

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neighbors import KNeighborsRegressor

from xgboost import XGBRegressor

from src.config import RANDOM_STATE, TEST_SIZE, VAL_SIZE, CAT_COLS, NUM_COLS


def split_data(df, target):
    X = df.drop(columns=[target, "Log_Global_Sales"])
    y = df["Log_Global_Sales"]

    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=TEST_SIZE + VAL_SIZE, random_state=RANDOM_STATE
    )

    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=TEST_SIZE/(TEST_SIZE+VAL_SIZE), random_state=RANDOM_STATE
    )

    return X_train, X_val, X_test, y_train, y_val, y_test


def build_models():
    models = {
        "linear": LinearRegression(),
        "ridge": Ridge(alpha=1.0),
        "knn": KNeighborsRegressor(n_neighbors=5),
        "rf": RandomForestRegressor(n_estimators=200, random_state=RANDOM_STATE),
        "gb": GradientBoostingRegressor(),
        "xgb": XGBRegressor(
            n_estimators=300,
            learning_rate=0.05,
            max_depth=6,
            random_state=RANDOM_STATE
        )
    }
    return models


def build_preprocessor():
    return ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), CAT_COLS),
            ("num", "passthrough", NUM_COLS)
        ]
    )


def build_pipeline(model):
    return Pipeline([
        ("prep", build_preprocessor()),
        ("model", model)
    ])