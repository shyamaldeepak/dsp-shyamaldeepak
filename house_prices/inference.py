# house_prices/inference.py
from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

from house_prices.preprocess import preprocess

MODEL_PATH = Path(__file__).parent.parent / "models" / "model.joblib"


def make_predictions(filepath: str) -> np.ndarray:
    """Load model and return predictions for input data.

    Args:
        filepath: Path to input CSV file.

    Returns:
        Array of predicted house prices.
    """
    pass