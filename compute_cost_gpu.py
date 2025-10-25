import cupy as cp


def compute_cost(x_train, y_train, w, b):
    m = x_train.shape[0]

    f_wb = cp.dot(x_train, w) + b
    err = f_wb - y_train

    cost = cp.sum(err**2) / (2 * m)

    return cost
