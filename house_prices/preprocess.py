# house_prices/preprocess.py
from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from house_prices import FEATURE_COLUMNS, MODELS_DIR

CONTINUOUS_FEATURES = ["GrLivArea", "LotArea"]
CATEGORICAL_FEATURES = ["BldgType", "HouseStyle"]
SCALER_PATH = MODELS_DIR / "scaler.joblib"
ENCODER_PATH = MODELS_DIR / "encoder.joblib"


def preprocess(df: pd.DataFrame, is_training: bool = False) -> pd.DataFrame:
    """Preprocess features for training or inference.

    Args:
        df: Raw dataframe with feature columns.
        is_training: If True, fit and save transformers.
            If False, load saved transformers.

    Returns:
        Preprocessed dataframe ready for model.
    """
    pass