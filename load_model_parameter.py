import json

import numpy as np


def load_model_parameters(file_postfix: str):
    with open(f"model_parameters_{file_postfix}.json", "r") as file:
        data = json.load(file)
    w = np.array(data["w"])
    b = data["b"]

    return w, b


if __name__ == "__main__":
    w, b = load_model_parameters("linear_regression")

    print(f"w: {w}")
    print(f"b: {b}")
