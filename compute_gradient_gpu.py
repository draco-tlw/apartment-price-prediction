import cupy as cp


def compute_gradient(x_train, y_train, w, b: float):
    (m, _) = x_train.shape  # m: number of examples, n: number of features

    f_wb = cp.dot(x_train, w) + b

    err = f_wb - y_train

    dj_dw = cp.dot(x_train.T, err) / m

    dj_db = cp.mean(err)

    return dj_dw, dj_db
