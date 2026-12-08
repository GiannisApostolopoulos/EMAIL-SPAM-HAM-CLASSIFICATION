
import numpy as np
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
import joblib
from pathlib import Path
import os


def load_data(X: np.array, categ_cols: tuple[int, ...] =(3, 4), bool_cols: tuple[int, ...] =(5, 15, 18), preprocessor=None, save_path=None):
    """"""

    num_cols = range(X.shape[1])
    continuous_cols = [j for j in num_cols if j not in categ_cols+bool_cols]

    X = X.astype(np.float64).copy()
    assert not np.isnan(X).any() and not np.isinf(X).any(), "dirty input"

    if preprocessor is not None:
        return preprocessor.transform(X)

    preprocessor = ColumnTransformer([
        ('num', StandardScaler(), continuous_cols),
        ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), list(categ_cols)),
        ('bool', 'passthrough', list(bool_cols))
    ])

    X_t = preprocessor.fit_transform(X)
    
    if save_path is not None:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(preprocessor, save_path)

    return X_t, preprocessor


if __name__ == "__main__":
    from src.config import NUMERICAL_DATA, MODELS
    X_train = np.load(NUMERICAL_DATA / "X_train.npy")

    load_data(X_train, categ_cols=(3, 4), bool_cols=(5, 15, 18), save_path=MODELS / "loader.joblib")