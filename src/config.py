"""All settings in one place so you can explain them in the viva."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
CLEAN_PATH = ROOT / "data" / "clean" / "listings.csv"
MODEL_DIR = ROOT / "models"

REF_YEAR = 2026  # car age = REF_YEAR - model year

CAT_COLS = ["make", "model", "city", "fuel", "transmission"]
NUM_COLS = ["age", "mileage", "engine_cc", "km_per_year"]

# Raw CSV headers differ between Kaggle datasets. Each canonical column lists
# the header names we accept (after lower-casing and replacing spaces with _).
# If your dataset uses another header, add it to the right list.
ALIASES = {
    "make": ["make", "brand", "company", "manufacturer"],
    "model": ["model", "name", "car_model", "model_name"],
    "year": ["year", "model_year", "manufacturing_year"],
    "mileage": ["mileage", "km", "kms", "kilometers", "odometer", "km_driven", "mileage_km"],
    "city": ["city", "location", "registered_city", "registration_city"],
    "fuel": ["fuel", "fuel_type", "engine_type"],
    "transmission": ["transmission", "gear", "transmission_type"],
    "engine_cc": ["engine_cc", "engine", "cc", "engine_capacity", "engine_size", "capacity"],
    "price": ["price", "price_pkr", "amount", "asking_price"],
}
REQUIRED = ["make", "model", "year", "mileage", "price"]

# Sanity limits used by cleaning (rows outside are dropped and counted).
PRICE_MIN, PRICE_MAX = 100_000, 100_000_000
MILEAGE_MAX = 1_000_000
YEAR_MIN, YEAR_MAX = 1990, REF_YEAR + 1
ENGINE_CC_MIN, ENGINE_CC_MAX = 600, 6000

# Price range model: 10th and 90th percentile => intended 80% range.
QUANTILE_LOW, QUANTILE_HIGH = 0.10, 0.90

# Anomaly rules (documented thresholds, used only to explain an anomaly).
ANOMALY_CONTAMINATION = 0.03
PRICE_FAR_BELOW = 0.30          # price 30%+ below the model estimate
LOW_KM_PER_YEAR = 3000          # below this on a car 4+ years old looks suspicious
LOW_KM_MIN_AGE = 4

# Confidence from how many similar cars the model saw (same make + model).
CONF_HIGH_N = 30
CONF_MEDIUM_N = 10
