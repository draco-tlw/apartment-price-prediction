import json

import numpy as np


def load_zscore_parameters():
    with open("zscore_parameters.json", "r") as file:
        data = json.load(file)
    mu = np.array(data["mu"])
    sigma = np.array(data["sigma"])

    return mu, sigma


if __name__ == "__main__":
    mu, sigma = load_zscore_parameters()

    print(f"mu: {mu}")
    print(f"sigma: {sigma}")
