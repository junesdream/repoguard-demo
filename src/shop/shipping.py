"""Shipping costs."""

from shop.models import Order

FREE_SHIPPING_FROM_CENTS = 5000


def shipping_cost(order: Order) -> float:
    """Return the shipping cost in euros."""
    if order.total_cents >= FREE_SHIPPING_FROM_CENTS:
        return 0.0
    return 4.99
