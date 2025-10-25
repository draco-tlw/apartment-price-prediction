import json

import numpy as np


def write_model_parameters(w: np.ndarray, b: float, file_postfix: str):
    with open(
        f"model_parameters_{file_postfix}.json",
        "w",
    ) as file:
        json.dump({"w": w.tolist(), "b": b}, file, ensure_ascii=False, indent=4)
