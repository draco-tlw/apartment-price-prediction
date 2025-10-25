import numpy as np

from get_train_data import get_train_data
from plot_train_data import plot_train_data
from write_zscore_parameters import write_zscore_parameters


def zscore_normalize_features(x_train: np.ndarray):
    mu: np.ndarray = np.mean(x_train, axis=0)
    sigma: np.ndarray = np.std(x_train, axis=0)

    x_train_norm: np.ndarray = (x_train - mu) / sigma

    return x_train_norm, mu, sigma


def main():
    x_train, y_train = get_train_data()

    x_train_norm, mu, sigma = zscore_normalize_features(x_train)

    write_zscore_parameters(mu, sigma)
    plot_train_data(x_train_norm, y_train, "z-score normalized", "z_score_normalized")


if __name__ == "__main__":
    main()
