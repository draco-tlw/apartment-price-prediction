from collections import defaultdict


def print_neighborhoods(
    neighborhood_stats: defaultdict[str, dict[str, int]],
    neighborhood_avg_prices: dict[str, float],
):
    combined_data = []
    for name, data in neighborhood_stats.items():
        combined_data.append(
            {
                "name": name,
                "count": data["count"],
                "avg_price": neighborhood_avg_prices[name]
                / 1_000_000_000,  # In billions
            }
        )

    combined_data.sort(key=lambda row: row["count"], reverse=True)

    print(f"{'Neighborhood':<25} | {'Count':>10} | {'Avg. Price (Billion T)':>25}")
    print("-" * 64)
    for row in combined_data:
        print(f"{row['name']:<25} | {row['count']:>10,} | {row['avg_price']:>25,.2f}")
