from collections import defaultdict

from datatypes.dataset_row import DatasetRow
from datatypes.raw_dataset_row import RawDatasetRow
from load_dataset import load_dataset
from plot_scaled_neighborhoods import plot_scaled_neighborhoods
from print_neighborhoods import print_neighborhoods
from prune_dataset import prune_dataset
from write_neighborhood_scales import write_neighborhood_scales


def scale_neighborhoods(pruned_dataset: list[RawDatasetRow]):
    neighborhood_stats = defaultdict(lambda: {"count": 0, "price_sum": 0})
    for row in pruned_dataset:
        stats = neighborhood_stats[row.neighborhood]
        stats["count"] += 1
        stats["price_sum"] += row.price_tomans

    neighborhood_avg_prices: dict[str, float] = {
        name: data["price_sum"] / data["count"]
        for (name, data) in neighborhood_stats.items()
    }

    max_avg_price = max([value for value in neighborhood_avg_prices.values()])

    neighborhood_scales: dict[str, float] = {
        key: value / max_avg_price for (key, value) in neighborhood_avg_prices.items()
    }

    scaled_dataset = [
        DatasetRow(
            row.price_tomans,
            row.area_sqm,
            row.year_built,
            row.num_rooms,
            row.building_total_floors,
            row.unit_floor,
            row.has_elevator,
            row.has_parking,
            row.has_storage_unit,
            neighborhood_scales[row.neighborhood],
        )
        for row in pruned_dataset
        if neighborhood_stats[row.neighborhood]["count"] >= 5
    ]

    print(
        f"Number of outliers removed: {len([row for row in pruned_dataset if neighborhood_stats[row.neighborhood]["count"] < 5])}"
    )

    return (
        scaled_dataset,
        neighborhood_stats,
        neighborhood_avg_prices,
        neighborhood_scales,
    )


def main():
    dataset = prune_dataset(load_dataset())

    (
        scaled_dataset,
        neighborhood_stats,
        neighborhood_avg_prices,
        neighborhood_scales,
    ) = scale_neighborhoods(dataset)

    print_neighborhoods(neighborhood_stats, neighborhood_avg_prices)
    write_neighborhood_scales(neighborhood_scales)
    plot_scaled_neighborhoods(scaled_dataset)


if __name__ == "__main__":
    main()
