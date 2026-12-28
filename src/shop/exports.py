"""Export orders to CSV files."""

import csv
from pathlib import Path

from shop.models import Order

EXPORT_DIR = Path("exports")


def write_orders_csv(orders: list[Order], path: Path) -> None:
    """Write one line per order."""
    with path.open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "customer_id", "total_cents", "status"])
        for order in orders:
            writer.writerow([order.id, order.customer_id, order.total_cents, order.status])
