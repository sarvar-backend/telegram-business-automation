from dataclasses import dataclass
from datetime import datetime


@dataclass
class Order:
    id: int
    status: str
    created_at: datetime


class OrderService:
    VALID_STATUSES = {
        "accepted",
        "production",
        "ready",
        "delivered",
        "cancelled",
    }

    def validate_status(self, status: str) -> None:
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid order status: {status}")

    def can_transition(self, current: str, new: str) -> bool:
        transitions = {
            "accepted": {"production", "cancelled"},
            "production": {"ready", "cancelled"},
            "ready": {"delivered"},
            "delivered": set(),
            "cancelled": set(),
        }

        return new in transitions.get(current, set())
