import matplotlib.pyplot as plt

from datatypes.raw_dataset_row import RawDatasetRow


def plot_dataset(dataset: list[RawDatasetRow]):

    y_data = ([row.price_tomans / 1_000_000_000 for row in dataset],)

    # --- price vs area
    plt.figure(figsize=(40, 25))
    plt.scatter(
        [row.area_sqm for row in dataset],
        y_data,
    )
    plt.title("Property Price vs. Area", fontsize=24)
    plt.xlabel("Area (Square Meters)", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig("output_plots/price_vs_area_plot.png")

    # --- price vs year
    plt.figure(figsize=(40, 25))
    plt.scatter([row.year_built for row in dataset], y_data)
    plt.title("Property Price vs. Year of built", fontsize=24)
    plt.xlabel("Year of built", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig("output_plots/price_vs_year_plot.png")

    # --- price vs rooms
    plt.figure(figsize=(40, 25))
    plt.scatter([row.num_rooms for row in dataset], y_data)
    plt.title("Property Price vs. Number of Rooms", fontsize=24)
    plt.xlabel("Number of Rooms", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig("output_plots/price_vs_rooms_plot.png")

    # --- price vs total floors
    plt.figure(figsize=(40, 25))
    plt.scatter([row.building_total_floors for row in dataset], y_data)
    plt.title("Property Price vs. Building total floors", fontsize=24)
    plt.xlabel("Building total floors", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig("output_plots/price_vs_building_total_floors.png")

    # --- price vs unit floor
    plt.figure(figsize=(40, 25))
    plt.scatter([row.unit_floor for row in dataset], y_data)
    plt.title("Property Price vs. Unit floor", fontsize=24)
    plt.xlabel("Unit floor", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig("output_plots/price_vs_unit_floor.png")
