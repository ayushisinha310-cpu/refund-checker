from __future__ import annotations

from decimal import Decimal

from .models import Decision, RefundRequest, RefundResult

MAX_DAYS = 7
MANAGER_APPROVAL_THRESHOLD = Decimal("1500")


def evaluate_refund(request: RefundRequest) -> RefundResult:
    """Evaluate a refund request against the Chai Corner Café SOP.

    Rules (checked in order):
    1. Refund allowed only within 7 days of purchase.
    2. Customer must show the bill.
    3. Opened food/drink gets no refund.
    4. Amount above ₹1,500 needs manager approval (only if 1-3 pass).

    Decision:
    - Any of rules 1-3 fails -> REJECT.
    - Rules 1-3 pass and amount is above ₹1,500 -> ASK_MANAGER.
    - Otherwise -> APPROVE.
    """
    if request.days_since_purchase < 0:
        raise ValueError("Days since purchase cannot be negative.")
    if request.amount < 0:
        raise ValueError("Refund amount cannot be negative.")

    # Rule 1: allowed only within 7 days of purchase.
    if request.days_since_purchase > MAX_DAYS:
        return RefundResult(
            decision=Decision.REJECT,
            reason=(
                f"Purchase was {request.days_since_purchase} days ago; "
                f"refunds are allowed only within {MAX_DAYS} days."
            ),
            payment_method=request.payment_method,
        )

    # Rule 2: customer must show the bill.
    if not request.has_bill:
        return RefundResult(
            decision=Decision.REJECT,
            reason="Customer cannot show the bill; a bill is required for a refund.",
            payment_method=request.payment_method,
        )

    # Rule 3: opened food/drink gets no refund.
    if request.is_opened:
        return RefundResult(
            decision=Decision.REJECT,
            reason="Item has been opened; opened food or drink is not refundable.",
            payment_method=request.payment_method,
        )

    # Rule 4: above ₹1,500 needs manager approval (rules 1-3 passed).
    if request.amount > MANAGER_APPROVAL_THRESHOLD:
        return RefundResult(
            decision=Decision.ASK_MANAGER,
            reason=(
                f"Amount ₹{request.amount} is above ₹{MANAGER_APPROVAL_THRESHOLD}; "
                "manager approval is required."
            ),
            payment_method=request.payment_method,
        )

    return RefundResult(
        decision=Decision.APPROVE,
        reason="All refund rules satisfied.",
        payment_method=request.payment_method,
    )
