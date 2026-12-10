"""ccpp_ml: small, tested ML package built around the Combined Cycle Power Plant (CCPP) dataset."""
from pathlib import Path

FEATURES = ["AT", "V", "AP", "RH"]
TARGET = "PE"
ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data" / "Data.csv"
MODEL_DIR = ROOT / "models"
__version__ = "1.0.0"
