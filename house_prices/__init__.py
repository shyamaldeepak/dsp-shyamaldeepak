# house_prices/__init__.py
from pathlib import Path

FEATURE_COLUMNS = ["GrLivArea", "LotArea", "BldgType", "HouseStyle"]
LABEL_COLUMN = "SalePrice"

MODELS_DIR = Path(__file__).parent.parent / "models"


