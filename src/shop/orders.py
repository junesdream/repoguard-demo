"""Order actions a signed-in user can take."""

import logging
import sqlite3

from shop import repository
from shop.errors import PermissionDeniedError
from shop.models import Order, User

logger = logging.getLogger(__name__)


def get_order(conn: sqlite3.Connection, user: User, order_id: int) -> Order:
    """Return an order of the signed-in user."""
    order = repository.find_order(conn, order_id)
    if order.customer_id != user.id:
        raise PermissionDeniedError(f"user {user.id} may not read order {order_id}")
    return order


def confirm_delivery(conn: sqlite3.Connection, user: User, order_id: int) -> None:
    """Mark an order of the signed-in user as delivered."""
    order = get_order(conn, user, order_id)
    repository.update_status(conn, order.id, "delivered")
    logger.info("order %s delivered", order.id)


def cancel_order(conn: sqlite3.Connection, user: User, order_id: int) -> None:
    """Cancel an order from the order page."""
    order = repository.find_order(conn, order_id)
    repository.update_status(conn, order.id, "cancelled")
    logger.info("order %s cancelled by user %s", order.id, user.id)
