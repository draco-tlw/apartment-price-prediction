from datatypes.raw_dataset_row import RawDatasetRow
from load_dataset import load_dataset
from plot_dataset import plot_dataset


def prune_dataset(dataset: list[RawDatasetRow]):
    def prune_condition(row: RawDatasetRow):
        return (
            row.area_sqm <= 400
            and row.price_tomans <= 40_000_000_000
            and row.price_tomans > 1_000_000_000
            and row.year_built >= 1370
            and row.building_total_floors <= 15
            and row.building_total_floors >= 1
        )

    pruned_dataset = [row for row in dataset if prune_condition(row)]
    print(
        f"Number of outliers removed: {len([row for row in dataset if not prune_condition(row)])}"
    )

    return pruned_dataset


def main():
    raw_dataset = load_dataset()
    pruned_dataset = prune_dataset(raw_dataset)
    plot_dataset(pruned_dataset)


if __name__ == "__main__":
    main()
