import sqlite3
from collections.abc import Iterator

import pytest

from shop import exports, orders, passwords, repository
from shop.errors import OrderNotFoundError, PermissionDeniedError
from shop.models import User

OWNER = User(id=1, email="owner@example.com")
STRANGER = User(id=2, email="stranger@example.com")


@pytest.fixture
def conn() -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(":memory:")
    repository.create_schema(connection)
    yield connection
    connection.close()


def test_owner_can_confirm_delivery(conn):
    order = repository.add_order(conn, OWNER.id, 1999)
    orders.confirm_delivery(conn, OWNER, order.id)
    assert orders.get_order(conn, OWNER, order.id).status == "delivered"


def test_stranger_cannot_read_order(conn):
    order = repository.add_order(conn, OWNER.id, 1999)
    with pytest.raises(PermissionDeniedError):
        orders.get_order(conn, STRANGER, order.id)


def test_missing_order_raises(conn):
    with pytest.raises(OrderNotFoundError):
        orders.get_order(conn, OWNER, 99)


def test_password_roundtrip():
    stored = passwords.hash_password("correct horse")
    assert passwords.verify_password("correct horse", stored)
    assert not passwords.verify_password("wrong", stored)


def test_export_writes_one_line_per_order(conn, tmp_path):
    order = repository.add_order(conn, OWNER.id, 1999)
    path = tmp_path / "orders.csv"
    exports.write_orders_csv([order], path)
    assert path.read_text().splitlines()[1] == "1,1,1999,open"
