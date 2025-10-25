import numpy as np


def compute_gradient(x_train: np.ndarray, y_train: np.ndarray, w: np.ndarray, b: float):
    (m, n) = x_train.shape  # m: number of examples, n: number of features

    dj_dw = np.zeros(n)
    dj_db: float = 0

    for i in range(m):
        f_wb = np.dot(w, x_train[i]) + b
        err = f_wb - y_train[i]

        for j in range(n):
            dj_dw[j] += err * x_train[i, j]

        dj_db += err

    dj_dw /= m
    dj_db /= m

    return dj_dw, dj_db
