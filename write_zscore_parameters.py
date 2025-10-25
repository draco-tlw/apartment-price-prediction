import json

import numpy as np


def write_zscore_parameters(mu: np.ndarray, sigma: np.ndarray):
    with open(
        f"zscore_parameters.json",
        "w",
    ) as file:
        json.dump({"mu": mu.tolist(), "sigma": sigma.tolist()}, file, indent=4)
