# house_prices/train.py
from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_log_error
from sklearn.model_selection import train_test_split

from house_prices import FEATURE_COLUMNS, LABEL_COLUMN, MODELS_DIR
from house_prices.preprocess import preprocess

MODEL_PATH = MODELS_DIR / "model.joblib"


def build_model(filepath: str) -> dict[str, float]:
    """Train model on data and return evaluation metrics.

    Args:
        filepath: Path to training CSV file.

    Returns:
        Dictionary with metric names as keys and values as floats.
    """
    pass