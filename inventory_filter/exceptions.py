class InventoryFilterError(Exception):
    """Base exception for inventory filtering errors."""
    pass


class MissingFilterCriteriaError(InventoryFilterError):
    """Raised when filter criteria is not provided."""
    pass


class InvalidFilterCriteriaError(InventoryFilterError):
    """Raised when filter criteria is invalid."""
    pass