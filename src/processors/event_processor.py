
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation


def convert_timestamp(value):
    """Convert Debezium PostgreSQL microseconds to a Python datetime."""
    if value is None:
        return None

    if isinstance(value, (int, float)):
        return datetime.fromtimestamp(value / 1_000_000, tz=timezone.utc).replace(tzinfo=None)

    if isinstance(value, str):
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
        except ValueError:
            return None

    return None


def process_event(event):
    """
    Extract the Debezium payload and prepare an order CDC event.

    Supported operations:
    c = create
    u = update
    r = initial snapshot/read
    d = delete
    """

    if not isinstance(event, dict):
        return None

    payload = event.get("payload", event)

    if not isinstance(payload, dict):
        return None

    operation = payload.get("op")

    if operation not in {"c", "u", "r", "d"}:
        return None

    order = payload.get("before") if operation == "d" else payload.get("after")

    if not isinstance(order, dict):
        return None

    try:
        amount = Decimal(str(order["amount"]))
        order_id = int(order["order_id"])
        customer_id = int(order["customer_id"])
    except (KeyError, ValueError, TypeError, InvalidOperation):
        return None

    source = payload.get("source") or {}

    return {
        "order_id": order_id,
        "customer_id": customer_id,
        "product_name": order.get("product_name"),
        "amount": amount,
        "order_status": order.get("order_status"),
        "updated_at": convert_timestamp(order.get("updated_at")),
        "source_operation": operation,
        "source_timestamp": payload.get("ts_ms") or source.get("ts_ms"),
    }
