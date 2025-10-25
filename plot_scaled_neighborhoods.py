import matplotlib.pyplot as plt

from datatypes.dataset_row import DatasetRow


def plot_scaled_neighborhoods(dataset: list[DatasetRow]):
    y_data = ([row.price_tomans / 1_000_000_000 for row in dataset],)

    plt.figure(figsize=(40, 25))
    plt.scatter(
        [row.neighborhood_scale for row in dataset],
        y_data,
    )
    plt.title("Property Price vs. Neighborhoods scale", fontsize=24)
    plt.xlabel("Neighborhoods scale", fontsize=18)
    plt.ylabel("Price (Billion Tomans)", fontsize=18)
    plt.grid(True)
    plt.ticklabel_format(style="plain", axis="both")
    plt.savefig("output_plots/price_vs_neighborhood_scales.png")
