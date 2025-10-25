import matplotlib.pyplot as plt
import numpy as np

from datatypes.raw_dataset_row import RawDatasetRow


def plot_train_data(
    x_train: np.ndarray, y_train: np.ndarray, label: str, files_postfix: str
):
    y = y_train / 1_000

    # --- price vs area
    plt.figure(figsize=(40, 25))
    plt.scatter(
        x_train[:, 0],
        y,
    )
    plt.title(f"Property Price vs. Area ({label})", fontsize=24)
    plt.xlabel("Area", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_area_{files_postfix}_plot.png")

    # --- price vs year
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 1], y)
    plt.title(f"Property Price vs. Year of built ({label})", fontsize=24)
    plt.xlabel("Year of built", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_year_{files_postfix}_plot.png")

    # --- price vs rooms
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 2], y)
    plt.title(f"Property Price vs. Number of Rooms ({label})", fontsize=24)
    plt.xlabel("Number of Rooms", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_rooms_{files_postfix}_plot.png")

    # --- price vs total floors
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 3], y)
    plt.title(f"Property Price vs. Building total floors ({label})", fontsize=24)
    plt.xlabel("Building total floors", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_building_total_floors_{files_postfix}_plot.png")

    # --- price vs unit floor
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 4], y)
    plt.title(f"Property Price vs. Unit floor ({label})", fontsize=24)
    plt.xlabel("Unit floor", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_unit_floor_{files_postfix}_plot.png")

    # --- price vs has elevator
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 5], y)
    plt.title(f"Property Price vs. Has Elevetor ({label})", fontsize=24)
    plt.xlabel("Has Elevetor", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_has_elevator_{files_postfix}_plot.png")

    # --- price vs has parking
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 6], y)
    plt.title(f"Property Price vs. Has Parking ({label})", fontsize=24)
    plt.xlabel("Has Parking", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_has_parking_{files_postfix}_plot.png")

    # --- price vs has storage unit
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 7], y)
    plt.title(f"Property Price vs. Has Storage Unit ({label})", fontsize=24)
    plt.xlabel("Has Storage Unit", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_has_storage_unit_{files_postfix}_plot.png")

    # --- price vs neighborhood scale
    plt.figure(figsize=(40, 25))
    plt.scatter(x_train[:, 8], y)
    plt.title(f"Property Price vs. Neighborhood scale ({label})", fontsize=24)
    plt.xlabel("Neighborhood Scale", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig(f"output_plots/price_vs_neighborhood_scale_{files_postfix}_plot.png")
