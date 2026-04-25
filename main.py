# main.py

import pandas as pd

from src.config import DATA_PATH, TARGET, RANDOM_STATE
from src.data import load_data, clean_data
from src.features import feature_engineering
from src.train import split_data, build_models, build_pipeline
from src.evaluate import evaluate_model
from src.utils import set_seed


def main():
    set_seed(RANDOM_STATE)

    # 1. load
    df = load_data(DATA_PATH)

    # 2. clean
    df = clean_data(df)

    # 3. features
    df = feature_engineering(df)

    # 4. split
    X_train, X_val, X_test, y_train, y_val, y_test = split_data(df, TARGET)

    # 5. models
    models = build_models()

    results = []

    for name, model in models.items():
        pipe = build_pipeline(model)

        pipe.fit(X_train, y_train)

        metrics = evaluate_model(pipe, X_val, y_val)
        metrics["model"] = name

        results.append(metrics)

        print(f"{name}: {metrics}")

    results_df = pd.DataFrame(results)
    print("\nFINAL RESULTS:\n", results_df.sort_values("RMSE"))

    # train best model on full train+val
    best_model_name = results_df.sort_values("RMSE").iloc[0]["model"]
    print("\nBest model:", best_model_name)


if __name__ == "__main__":
    main()