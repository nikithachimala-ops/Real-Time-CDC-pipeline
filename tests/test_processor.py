
from decimal import Decimal
from datetime import datetime

from src.processors.event_processor import process_event, convert_timestamp


def create_event(operation="u", status="DELIVERED"):
    return {
        "payload": {
            "op": operation,
            "before": {
                "order_id": 1,
                "customer_id": 1,
                "product_name": "Laptop",
                "amount": "65000.00",
                "order_status": "CONFIRMED",
                "updated_at": 1797591248377834,
            },
            "after": {
                "order_id": 1,
                "customer_id": 1,
                "product_name": "Laptop",
                "amount": "65000.00",
                "order_status": status,
                "updated_at": 1797591248377834,
            },
            "source": {"ts_ms": 1797591248380},
            "ts_ms": 1797591248451,
        }
    }


def test_update_event():
    result = process_event(create_event("u", "DELIVERED"))

    assert result["order_id"] == 1
    assert result["order_status"] == "DELIVERED"
    assert result["source_operation"] == "u"


def test_snapshot_event():
    result = process_event(create_event("r", "CONFIRMED"))

    assert result["source_operation"] == "r"
    assert result["order_status"] == "CONFIRMED"


def test_amount_conversion():
    result = process_event(create_event())

    assert result["amount"] == Decimal("65000.00")


def test_delete_event():
    result = process_event(create_event("d"))

    assert result["source_operation"] == "d"
    assert result["order_id"] == 1


def test_invalid_event():
    result = process_event({"payload": {"op": "x"}})

    assert result is None


def test_timestamp_conversion():
    result = convert_timestamp(1797591248377834)

    assert isinstance(result, datetime)
