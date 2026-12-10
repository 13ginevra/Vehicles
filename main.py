"""Command-line interface to query the national fleet toy data set."""

import argparse

from fleet_package.fleet_module import vehicles
from fleet_package.fleet_module import get_top_vehicle_counts_by_euro_limit
from fleet_package.fleet_registry import Fleet_Registry

def get_euro_standards():
    """Return the list of Euro standards found in the data (e.g. 0, 1, 5B)."""
    standards = []
    for areas in vehicles.values():
        for categories in areas.values():
            for counts in categories.values():
                for standard in counts:
                    if standard not in standards:
                        standards.append(standard)
    return standards


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Query top vehicle counts by type and emission "
                    "standard from the national fleet data set."
    )
    parser.add_argument(
        "--top",
        type=int,
        required=True,
        help="Number of top records to display (e.g., 3)"
    )
    parser.add_argument(
        "--type",
        required=True,
        choices=list(vehicles),
        help="Type of vehicle to query (choose from: moto, bus)"
    )
    parser.add_argument(
        "--max_euro_standard",
        required=True,
        choices=get_euro_standards(),
        help="Maximum Euro emission standard upper limit (e.g., 0, 1)"
    )
    args = parser.parse_args()

    get_top_vehicle_counts_by_euro_limit(
        args.type, args.max_euro_standard, args.top
    )


registry = Fleet_Registry.load_from_csv(
    "moto.csv",
    "bus.csv"
)

parser = argparse.ArgumentParser(
    description="Query top vehicle counts by type and emission standard from the national fleet dataset."
)

parser.add_argument(
    "--type",
    type=str,
    required=True,
    choices=["moto", "bus"],
    help="Type of vehicle to query (choose from: moto, bus)"
)

parser.add_argument(
    "--top",
    type=int,
    required=True,
    help="Number of top records to display (e.g. 3)"
)

parser.add_argument(
    "--max_euro_standard",
    type=str,
    required=True,
    help="Maximum Euro emission standard upper limit (e.g. EURO 0)"
)

results = registry.get_top_vehicle_counts_by_euro_limit(
    args.type,
    args.top,
    args.max_euro_standard
)

if not results:
    print("No matching vehicles found.")
    
else:
    for vehicle in results:
        print(vehicle)