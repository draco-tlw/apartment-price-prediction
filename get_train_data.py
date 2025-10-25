import numpy as np

from load_dataset import load_dataset
from map_features import map_features
from prune_dataset import prune_dataset
from scale_neighborhoods import scale_neighborhoods


def get_train_data():

    dataset, *_ = scale_neighborhoods(prune_dataset(load_dataset()))

    x_train = np.array([map_features(row) for row in dataset])

    y_train = np.array([row.price_tomans / 1_000_000 for row in dataset])

    return x_train, y_train


def main():
    x_train, y_train = get_train_data()

    print("x_train shape: ", x_train.shape)
    print("y_train shape: ", y_train.shape)


if __name__ == "__main__":
    main()
