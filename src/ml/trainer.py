
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold
import numpy as np


def model(X, y):
    
    rf = RandomForestClassifier(n_estimators=300, random_state=42)
    cv = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)

    scores = []

    for train_idx, class_idx in cv.split(X, y):
        rf.fit(X[train_idx], y[train_idx])
        scores.append(rf.score(X[class_idx], y[class_idx]))

    return scores

if __name__ == "__main__":
    from src.config import NUMERICAL_DATA, MODELS
    import joblib
    from src.ml.load_data import load_data

    X_train = np.load(NUMERICAL_DATA / "X_train.npy")
    y_train = np.load(NUMERICAL_DATA / "y_train.npy")
    preprocessor = joblib.load(MODELS / "loader.joblib")
    X_train_final = load_data(X_train, preprocessor=preprocessor)
    res = model(X_train_final, y_train)
    print(res)