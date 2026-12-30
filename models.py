from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class PaymentMethod(Enum):
    CASH = "cash"
    UPI = "upi"

    @classmethod
    def from_input(cls, value: str) -> "PaymentMethod":
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        allowed = ", ".join(m.value for m in cls)
        raise ValueError(f"Invalid payment method {value!r}. Choose one of: {allowed}.")


class Decision(Enum):
    APPROVE = "APPROVE"
    REJECT = "REJECT"
    ASK_MANAGER = "ASK_MANAGER"


@dataclass(frozen=True, slots=True)
class RefundRequest:
    days_since_purchase: int
    has_bill: bool
    is_opened: bool
    amount: Decimal
    payment_method: PaymentMethod


@dataclass(frozen=True, slots=True)
class RefundResult:
    decision: Decision
    reason: str
    payment_method: PaymentMethod
