import numpy as np

from load_model_parameter import load_model_parameters
from load_zscore_parameter import load_zscore_parameters
from map_features import DatasetRow, map_features


def predict(x: np.ndarray, w: np.ndarray, b: float):
    p: float = np.dot(w, x) + b
    return p


def main():
    w, b = load_model_parameters("polynomial_regression")
    mu, sigma = load_zscore_parameters()

    x = map_features(DatasetRow(0, 90, 1400, 2, 5, 3, 1, 1, 1, 0.09813070288133642))
    x_norm = (np.array(x) - mu) / sigma

    print(round(predict(x_norm, w, b)))


if __name__ == "__main__":
    main()
