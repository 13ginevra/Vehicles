"""Command-line interface to query the national fleet data set."""

import argparse

from fleet_package.fleet_registry import Fleet_Registry


# ---------------------------------------------------------------------------
# Task 2 (toy data), replaced by Task 3. Kept commented out for reference.
# ---------------------------------------------------------------------------
# """Command-line interface to query the national fleet toy data set."""
#
# import argparse
#
# from fleet_package.fleet_module import vehicles
# from fleet_package.fleet_module import get_top_vehicle_counts_by_euro_limit
#
# def get_euro_standards():
#     """Return the list of Euro standards found in the data (e.g. 0, 1, 5B)."""
#     standards = []
#     for areas in vehicles.values():
#         for categories in areas.values():
#             for counts in categories.values():
#                 for standard in counts:
#                     if standard not in standards:
#                         standards.append(standard)
#     return standards
#
#
# if __name__ == "__main__":
#     parser = argparse.ArgumentParser(
#         description="Query top vehicle counts by type and emission "
#                     "standard from the national fleet data set."
#     )
#     parser.add_argument(
#         "--top",
#         type=int,
#         required=True,
#         help="Number of top records to display (e.g., 3)"
#     )
#     parser.add_argument(
#         "--type",
#         required=True,
#         choices=list(vehicles),
#         help="Type of vehicle to query (choose from: moto, bus)"
#     )
#     parser.add_argument(
#         "--max_euro_standard",
#         required=True,
#         choices=get_euro_standards(),
#         help="Maximum Euro emission standard upper limit (e.g., 0, 1)"
#     )
#     args = parser.parse_args()
#
#     get_top_vehicle_counts_by_euro_limit(
#         args.type, args.max_euro_standard, args.top
#     )


# ---------------------------------------------------------------------------
# Task 3 (CSV files and classes)
# ---------------------------------------------------------------------------
def positive_int(text):
    """Convert a command-line value to an integer greater than zero."""
    number = int(text)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be greater than 0")
    return number


# Entry point of the program: this is where the CLI is built.
def main():
    """Load the data, read the arguments and print the matching records."""
    registry = Fleet_Registry.load_from_csv()

    # define the command-line arguments, all of them required
    parser = argparse.ArgumentParser(
        description="Query top vehicle counts by type and emission "
                    "standard from the national fleet data set."
    )
    parser.add_argument(
        "--type",
        required=True,
        choices=["moto", "bus"],
        help="Type of vehicle to query"
    )
    parser.add_argument(
        "--top",
        type=positive_int,
        required=True,
        help="Number of top records to display (e.g. 3)"
    )
    # no choices here: the valid values depend on --type,
    # so they are checked after parsing
    parser.add_argument(
        "--max_euro_standard",
        required=True,
        help="Maximum Euro standard (moto: 0 to 5, bus: 0 to 6E, e.g. 6B)"
    )
    args = parser.parse_args()

    # on an invalid standard, print the message and exit without a traceback
    try:
        registry.validate_euro(args.type, args.max_euro_standard)
    except ValueError as error:
        parser.error(str(error))

    # run the query and print each result with its __str__ method
    results = registry.get_top_vehicle_counts_by_euro_limit(
        args.type, args.top, args.max_euro_standard
    )

    if not results:
        print("No matching vehicles found.")
    else:
        for vehicle in results:
            print(vehicle)


# run main() only when this file is executed, not when it is imported
if __name__ == "__main__":
    main()
