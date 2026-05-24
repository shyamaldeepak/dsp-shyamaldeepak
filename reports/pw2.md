# PW2 Evaluation

*Generated: 2026-05-24 13:49*

**Grade: 10.5/20.0**

## Issues

Missing folders:
- models

- Functions 2-10 lines (Violations:
  house_prices/preprocess.py:preprocess=1lines
  house_prices/train.py:build_model=1lines
  house_prices/inference.py:make_predictions=1lines)
- flake8 passes (flake8 errors: house_prices/__init__.py:9:1: W391 blank line at end of file
house_prices/inference.py:6:1: F401 'joblib' imported but unused
house_prices/inference.py:8:1: F401 'pandas as pd' imported but unused
house_prices/inference.py:9:1: F401 'sklearn.linear_model.LinearRegression' imported but unused
house_prices/inference.py:11:1: F401 'house_prices.preprocess.preprocess' imported but unused
house_prices/inference.py:25:9: W292 no newline at end of file
house_prices/preprocess.py:4:1: F401 'pathlib.Path' imported but unused
house_prices/preprocess.py:6:1: F401 'joblib' imported but unused
house_prices/preprocess.py:8:1: F401 'sklearn.preprocessing.OneHotEncoder' imported but unused
house_prices/preprocess.py:8:1: F401 'sklearn.preprocessing.StandardScaler' imported but unused
house_prices/preprocess.py:10:1: F401 'house_prices.FEATURE_COLUMNS' imported but unused
house_prices/preprocess.py:29:9: W292 no newline at end of file
house_prices/train.py:4:1: F401 'pathlib.Path' imported but unused
house_prices/train.py:6:1: F401 'joblib' imported but unused
house_prices/train.py:7:1: F401 'numpy as np' imported but unused
house_prices/train.py:8:1: F401 'pandas as pd' imported but unused
house_prices/train.py:9:1: F401 'sklearn.linear_model.LinearRegression' imported but unused
house_prices/train.py:10:1: F401 'sklearn.metrics.mean_squared_log_error' imported but unused
house_prices/train.py:11:1: F401 'sklearn.model_selection.train_test_split' imported but unused
house_prices/train.py:13:1: F401 'house_prices.FEATURE_COLUMNS' imported but unused
house_prices/train.py:13:1: F401 'house_prices.LABEL_COLUMN' imported but unused
house_prices/train.py:14:1: F401 'house_prices.preprocess.preprocess' imported but unused
house_prices/train.py:28:9: W292 no newline at end of file
23)
- .fit() called in training (No .fit() call found in training)
- build_model returns dict[str, float] (AssertionError: Expected dict, got <class 'NoneType'>)
- make_predictions returns array (AssertionError: Expected ndarray, got <class 'NoneType'>)
- Artifacts saved after training (No artifacts created in models/)
- No unauthorized imports (Unauthorized: __future__)
- AI usage suspected (FLAG: Large commit detected)
- pyproject.toml exists & installable (No pyproject.toml)
- Error handling for missing files (No error raised for missing file)
