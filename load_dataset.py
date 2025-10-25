import csv

from datatypes.raw_dataset_row import RawDatasetRow


def load_dataset():
    dataset: list[RawDatasetRow] = []

    with open(
        "./dataset-2025-10-18_17-04-01.csv", "r", newline="", encoding="utf-8"
    ) as file:
        reader = csv.reader(file)

        for i, row in enumerate(reader):
            if i == 0:
                continue

            dataset.append(
                RawDatasetRow(
                    int(row[0]),
                    int(row[1]),
                    int(row[2]),
                    int(row[3]),
                    int(row[4]),
                    int(row[5]),
                    int(row[6]),
                    int(row[7]),
                    int(row[8]),
                    row[9],
                )
            )

    return dataset


if __name__ == "__main__":
    print(load_dataset())
