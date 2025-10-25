import cupy as cp
import numpy as np

from compute_cost_gpu import compute_cost
from compute_gradient_gpu import compute_gradient


def gradient_descent(
    x_train: np.ndarray,
    y_train: np.ndarray,
    w_in: np.ndarray,
    b_in: float,
    alpha: float,
    iters: int,
):
    x_train_gpu = cp.asarray(x_train)
    y_train_gpu = cp.asarray(y_train)

    j_history: list[float] = []
    w_gpu = cp.asarray(w_in)
    b_gpu = float(b_in)

    print(f"Starting gradient descent with alpha={alpha}, iterations={iters}")
    for i in range(iters):
        dj_dw, dj_db = compute_gradient(x_train_gpu, y_train_gpu, w_gpu, b_gpu)

        w_gpu -= alpha * dj_dw
        b_gpu -= alpha * dj_db

        cost_gpu = compute_cost(x_train_gpu, y_train_gpu, w_gpu, b_gpu)
        j_history.append(float(cost_gpu))

        if len(j_history) > 1 and j_history[-1] > j_history[-2]:
            print(
                f"Cost is increasing! (from {j_history[-2]:.2f} to {j_history[-1]:.2f}). Gradient descent is diverging."
            )

        if i % 100 == 0:
            print(f"Iteration {i:4d}: Cost {j_history[-1]:8.2f}   ")

    print(f"Final cost: {j_history[-1]:.4f}")
    print(f"Final w: {w_gpu}")
    print(f"Final b: {b_gpu:.4f}")

    w = cp.asnumpy(w_gpu)
    b = float(b_gpu)

    return w, b, j_history
