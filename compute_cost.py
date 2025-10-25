import numpy as np


def compute_cost(x_train: np.ndarray, y_train: np.ndarray, w, b):
    m = x_train.shape[0]

    cost = 0
    for i in range(m):
        f_wb = np.dot(w, x_train[i]) + b
        cost += (f_wb - y_train[i]) ** 2

    cost /= 2 * m
    return cost
