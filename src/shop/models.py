"""Data classes shared by all modules."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class User:
    id: int
    email: str


@dataclass(frozen=True)
class Order:
    id: int
    customer_id: int
    total_cents: int
    status: str
    created_at: datetime
