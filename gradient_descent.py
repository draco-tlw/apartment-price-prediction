import numpy as np

from compute_cost import compute_cost
from compute_gradient import compute_gradient


def gradient_descent(
    x_train: np.ndarray,
    y_train: np.ndarray,
    alpha: float,
    iters: int,
):
    (_, n) = x_train.shape  # n: number of features

    j_history: list[float] = []
    w = np.zeros(n)
    b = 0.0

    print(f"Starting gradient descent with alpha={alpha}, iterations={iters}")
    for i in range(iters):
        dj_dw, dj_db = compute_gradient(x_train, y_train, w, b)

        w -= alpha * dj_dw
        b -= alpha * dj_db

        j_history.append(compute_cost(x_train, y_train, w, b))

        if len(j_history) > 1 and j_history[-1] > j_history[-2]:
            print(
                f"Cost is increasing! (from {j_history[-2]:.2f} to {j_history[-1]:.2f}). Gradient descent is diverging."
            )

        if i % 10 == 0:
            print(f"Iteration {i:4d}: Cost {j_history[-1]:8.2f}   ")

    print(f"Final cost: {j_history[-1]:.4f}")
    print(f"Final w: {w}")
    print(f"Final b: {b:.4f}")

    return w, b, j_history
