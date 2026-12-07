import pandas as pd
import numpy as np
from src.config import NUMERICAL_DATA

# Load features and labels
X = np.load(NUMERICAL_DATA / "X.npy")
y = np.load(NUMERICAL_DATA / "y.npy")
df = pd.DataFrame(X)

# Print summary statistics 
print(df.describe().T.round(2).to_markdown())

# Check missing values per column
print(df.isnull().sum())

# Count and locate duplicate rows
dup_mask = df.duplicated(keep="first")
print(f"Duplicates count: {dup_mask.sum()}")
print(f"Duplicate indices: {np.where(dup_mask)[0]}")

