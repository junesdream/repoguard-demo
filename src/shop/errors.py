"""Exceptions raised by the shop."""


class ShopError(Exception):
    """Base class for all shop errors."""


class OrderNotFoundError(ShopError):
    """The order does not exist."""


class PermissionDeniedError(ShopError):
    """The user may not access this record."""
