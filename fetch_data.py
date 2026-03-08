import pandas as pd
from sklearn.datasets import fetch_openml
import os

os.makedirs('data', exist_ok=True)

# Fetch Ames housing dataset from OpenML (identical/very similar to Kaggle house prices)
print("Fetching dataset...")
housing = fetch_openml(name="house_prices", as_frame=True, parser="auto")
df = housing.frame

# Split into train and test
# Usually Kaggle has 1460 train rows, let's just make a split for train/test
train_df = df.iloc[:1460].copy()
test_df = df.iloc[1460:].copy()

# Remove target from test
if 'SalePrice' in test_df.columns:
    test_df.drop('SalePrice', axis=1, inplace=True)

train_df.to_csv('data/train.csv', index=False)
test_df.to_csv('data/test.csv', index=False)
print("Saved data/train.csv and data/test.csv")
