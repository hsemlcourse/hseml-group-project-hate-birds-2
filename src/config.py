# src/config.py

RANDOM_STATE = 42

DATA_PATH = "data/raw/vgsales.csv"

TARGET = "Global_Sales"

NUM_COLS = ["Year", "NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]

CAT_COLS = ["Platform", "Genre", "Publisher"]

TEST_SIZE = 0.15
VAL_SIZE = 0.15