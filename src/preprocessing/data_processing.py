import pandas as pd
import numpy as np
from src.config import NUMERICAL_DATA

# Load raw features and labels
matrix = np.load(NUMERICAL_DATA / "X.npy")
vector = np.load(NUMERICAL_DATA / "y.npy")

# Create working copies
new_matrix = matrix.copy()
new_vector = vector.copy()

# Replace NaN values in column 3 (time of day) with median (3)
mask = np.isnan(new_matrix[:, 3])
new_matrix[mask, 3] = 3

# Replace NaN values in column 4 (day of week) with mode
col4 = new_matrix[:, 4]
nan4 = np.isnan(col4)
mode = np.bincount(col4[~nan4].astype(int)).argmax()
new_matrix[nan4, 4] = mode

# Delete rows with NaN values in columns 6, 7, and 8
mask = np.isnan(new_matrix[:, 6:9]).any(axis=1)
new_matrix = new_matrix[~mask]
new_vector = new_vector[~mask]

# Remove duplicate rows from both X and y
unique_mask = ~pd.DataFrame(new_matrix).duplicated(keep="first").to_numpy()
new_matrix = new_matrix[unique_mask]
new_vector = new_vector[unique_mask]

# Save cleaned arrays 
np.save(NUMERICAL_DATA / "X_clean.npy", new_matrix)
np.save(NUMERICAL_DATA / "y_clean.npy", new_vector)

print(f"Saved X_new: {new_matrix.shape}, y_new: {new_vector.shape}")