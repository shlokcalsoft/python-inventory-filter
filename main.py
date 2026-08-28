import argparse
import json

from inventory_filter.inventory import InventoryFilter
from inventory_filter.exceptions import (
    MissingFilterCriteriaError,
    InvalidFilterCriteriaError
)


def print_result(criteria, result):
    """Display the filtering result in JSON format."""

    print(f"\nFilter Criteria: {criteria}")
    print("-" * 50)

    print(json.dumps(result, indent=4))


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Filter inventory information based on "
            "Memory, CPU, or OS type."
        )
    )

    parser.add_argument(
        "criteria",
        nargs="?",
        help="memory, cpu, linux, or windows"
    )

    parser.add_argument(
        "--file",
        default="data/inventory.json",
        help="Path to inventory JSON file"
    )

    args = parser.parse_args()

    try:

        inventory_filter = InventoryFilter(args.file)

        result = inventory_filter.filter_inventory(
            args.criteria
        )

        print_result(args.criteria, result)

    except MissingFilterCriteriaError as error:

        print(f"\nERROR: {error}")

    except InvalidFilterCriteriaError as error:

        print(f"\nERROR: {error}")

    except (FileNotFoundError, ValueError) as error:

        print(f"\nERROR: {error}")


if __name__ == "__main__":
    main()