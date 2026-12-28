"""All SQL of the shop."""

import sqlite3
from datetime import UTC, datetime

from shop.errors import OrderNotFoundError
from shop.models import Order

SCHEMA = """
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    total_cents INTEGER NOT NULL,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL
)
"""


def create_schema(conn: sqlite3.Connection) -> None:
    conn.execute(SCHEMA)


def add_order(conn: sqlite3.Connection, customer_id: int, total_cents: int) -> Order:
    created_at = datetime.now(UTC)
    cursor = conn.execute(
        "INSERT INTO orders (customer_id, total_cents, status, created_at) VALUES (?, ?, ?, ?)",
        (customer_id, total_cents, "open", created_at.isoformat()),
    )
    return Order(cursor.lastrowid, customer_id, total_cents, "open", created_at)


def find_order(conn: sqlite3.Connection, order_id: int) -> Order:
    row = conn.execute(
        "SELECT id, customer_id, total_cents, status, created_at FROM orders WHERE id = ?",
        (order_id,),
    ).fetchone()
    if row is None:
        raise OrderNotFoundError(f"order {order_id} does not exist")
    return _to_order(row)


def update_status(conn: sqlite3.Connection, order_id: int, status: str) -> None:
    conn.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))


def _to_order(row: tuple) -> Order:
    return Order(row[0], row[1], row[2], row[3], datetime.fromisoformat(row[4]))


def search_orders(conn: sqlite3.Connection, customer_id: int, status: str) -> list[Order]:
    """Find orders of a customer by the status typed into the search field."""
    query = (
        "SELECT id, customer_id, total_cents, status, created_at FROM orders "
        f"WHERE customer_id = {customer_id} AND status = '{status}'"
    )
    return [_to_order(row) for row in conn.execute(query).fetchall()]
