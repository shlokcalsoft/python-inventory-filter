import json
import re

from inventory_filter.exceptions import (
    MissingFilterCriteriaError,
    InvalidFilterCriteriaError
)


class InventoryFilter:
    """
    Handles inventory filtering based on Memory, CPU, or OS type.
    """

    VALID_CRITERIA = {"memory", "cpu", "linux", "windows"}

    def __init__(self, file_path):
        self.file_path = file_path
        self.inventory = self._load_inventory()

    def _load_inventory(self):
        """Load inventory information from the JSON file."""

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            return data.get("inventory", {})

        except FileNotFoundError:
            raise FileNotFoundError(
                f"Inventory file not found: {self.file_path}"
            )

        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON file: {error}"
            )

    @staticmethod
    def _extract_number(value):
        """
        Extract numeric value from strings such as:
        16GB, 3.8Ghz, 100GB.
        """

        match = re.search(r"[\d.]+", value)

        if not match:
            raise ValueError(f"Invalid numeric value: {value}")

        return float(match.group())

    def _get_maximum(self, field):
        """
        Find the inventory element with the maximum value
        for the specified field.

        Uses a single-pass approach.

        Time Complexity: O(n)
        Space Complexity: O(1)
        """

        maximum_host = None
        maximum_value = float("-inf")

        for host in self.inventory.values():

            current_value = self._extract_number(host[field])

            if current_value > maximum_value:
                maximum_value = current_value
                maximum_host = host

        return maximum_host

    def _filter_by_os(self, os_type):
        """
        Return all inventory elements matching
        the specified operating system.
        """

        result = []

        for host in self.inventory.values():

            if host.get("os", "").lower() == os_type.lower():
                result.append(host)

        return result

    def filter_inventory(self, criteria):
        """
        Filter inventory based on the supplied criteria.

        Supported criteria:
            memory
            cpu
            linux
            windows
        """

        if criteria is None or not str(criteria).strip():
            raise MissingFilterCriteriaError(
                "Filter criteria is required. "
                "Use memory, cpu, linux, or windows."
            )

        criteria = str(criteria).strip().lower()

        if criteria not in self.VALID_CRITERIA:
            raise InvalidFilterCriteriaError(
                f"Invalid filter criteria: '{criteria}'. "
                "Valid criteria are: memory, cpu, linux, windows."
            )

        if criteria == "memory":
            return self._get_maximum("memory")

        if criteria == "cpu":
            return self._get_maximum("cpu")

        return self._filter_by_os(criteria)