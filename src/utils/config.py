"""Constantes e caminhos padrão do pipeline."""

RANDOM_STATE = 42
TEST_SIZE = 0.2

TARGET_COLUMN = "price"
REFERENCE_YEAR = 2024

DEFAULT_RAW_PATH = "data/raw/used_cars.csv"
DEFAULT_PROCESSED_PATH = "data/processed/used_cars_processed.csv"
DEFAULT_MODEL_PATH = "models_saved/random_forest_car_model.pkl"
DEFAULT_METRICS_PATH = "metrics/results.json"
FIGURES_DIR = "metrics/figures"

KAGGLE_DATASET = "austinreese/craigslist-carstrucks-data"
KAGGLE_SOURCE_FILE = "vehicles.csv"

PRICE_MIN = 500
PRICE_MAX = 200_000
YEAR_MIN = 1990
YEAR_MAX = 2024

RF_N_ESTIMATORS = 100

USEFUL_COLUMNS = [
    "brand",
    "year",
    "mileage",
    "price",
    "fuel",
    "transmission",
    "condition",
    "type",
]

KAGGLE_COLUMN_MAP = {"manufacturer": "brand", "odometer": "mileage"}
