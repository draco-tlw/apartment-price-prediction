import matplotlib.pyplot as plt
import numpy as np

from datatypes.raw_dataset_row import RawDatasetRow
from get_train_data import get_train_data
from load_model_parameter import load_model_parameters
from predict import predict
from zscore_normalize_features import zscore_normalize_features


def plot_model_train_data(
    x_train: np.ndarray,
    y_train: np.ndarray,
    w: np.ndarray,
    b: float,
    label: str,
    files_postfix: str,
):
    y_train_scaled = y_train / 1_000
    y_predict = np.array([predict(x, w, b) for x in x_train])
    y_predict_scaled = y_predict / 1_000

    # --- price vs area
    plt.figure(figsize=(40, 25))
    plt.scatter(
        x_train[:, 0],
        y_train_scaled,
    )
    plt.scatter(
        x_train[:, 0],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Area ({label})", fontsize=24)
    plt.xlabel("Area", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/model_on_price_vs_area_{files_postfix}_plot.png")

    # --- price vs year
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 1], y_train_scaled)
    plt.scatter(
        x_train[:, 1],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Year of built ({label})", fontsize=24)
    plt.xlabel("Year of built", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/model_on_price_vs_year_{files_postfix}_plot.png")

    # --- price vs rooms
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 2], y_train_scaled)
    plt.scatter(
        x_train[:, 2],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Number of Rooms ({label})", fontsize=24)
    plt.xlabel("Number of Rooms", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/model_on_price_vs_rooms_{files_postfix}_plot.png")

    # --- price vs total floors
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 3], y_train_scaled)
    plt.scatter(
        x_train[:, 3],
        y_predict_scaled,
    )
    plt.title(
        f"Model on Property Price vs. Building total floors ({label})", fontsize=24
    )
    plt.xlabel("Building total floors", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(
        f"output_plots/model_on_price_vs_building_total_floors_{files_postfix}_plot.png"
    )

    # --- price vs unit floor
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 4], y_train_scaled)
    plt.scatter(
        x_train[:, 4],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Unit floor ({label})", fontsize=24)
    plt.xlabel("Unit floor", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/model_on_price_vs_unit_floor_{files_postfix}_plot.png")

    # --- price vs has elevator
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 5], y_train_scaled)
    plt.scatter(
        x_train[:, 5],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Has Elevetor ({label})", fontsize=24)
    plt.xlabel("Has Elevetor", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/model_on_price_vs_has_elevator_{files_postfix}_plot.png")

    # --- price vs has parking
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 6], y_train_scaled)
    plt.scatter(
        x_train[:, 6],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Has Parking ({label})", fontsize=24)
    plt.xlabel("Has Parking", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/model_on_price_vs_has_parking_{files_postfix}_plot.png")

    # --- price vs has storage unit
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 7], y_train_scaled)
    plt.scatter(
        x_train[:, 7],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Has Storage Unit ({label})", fontsize=24)
    plt.xlabel("Has Storage Unit", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(
        f"output_plots/model_on_price_vs_has_storage_unit_{files_postfix}_plot.png"
    )

    # --- price vs neighborhood scale
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 8], y_train_scaled)
    plt.scatter(
        x_train[:, 8],
        y_predict_scaled,
    )
    plt.title(f"Model on Property Price vs. Neighborhood scale ({label})", fontsize=24)
    plt.xlabel("Neighborhood Scale", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(
        f"output_plots/model_on_price_vs_neighborhood_scale_{files_postfix}_plot.png"
    )


def main():
    x_train, y_train = get_train_data()
    x_train_norm, *_ = zscore_normalize_features(x_train)
    w, b = load_model_parameters("polynomial_regression")

    plot_model_train_data(
        x_train_norm, y_train, w, b, "Polynomial Regression", "polynomial_regression"
    )


if __name__ == "__main__":
    main()
