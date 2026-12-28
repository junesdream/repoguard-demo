"""Client for PayFake, an invented payment provider."""

import logging
import os

import httpx

from shop.models import Order

logger = logging.getLogger(__name__)

API_URL = "https://api.payfake.example/v1"
API_KEY = os.environ.get("PAYFAKE_API_KEY", "")


def charge(order: Order) -> str:
    """Charge an order and return the payment ID."""
    response = httpx.post(
        f"{API_URL}/charges",
        json={"order_id": order.id, "amount_cents": order.total_cents},
        headers={"Authorization": f"Bearer {API_KEY}"},
        timeout=10.0,
    )
    response.raise_for_status()
    logger.info("order %s charged", order.id)
    return response.json()["payment_id"]


def is_available() -> bool:
    """Tell whether PayFake accepts payments right now."""
    response = httpx.get(f"{API_URL}/health")
    return response.status_code == httpx.codes.OK
