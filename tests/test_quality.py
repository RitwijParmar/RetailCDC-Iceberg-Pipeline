import pytest

from retail_cdc.models import CDCEvent
from retail_cdc.quality import validate_events


def test_validate_events_rejects_duplicate_lsn_for_same_key():
    events = [
        CDCEvent("orders", "order-1", "c", 5, "2026-01-01T00:00:00Z", None, {"order_id": "order-1"}),
        CDCEvent("orders", "order-1", "u", 5, "2026-01-01T00:00:01Z", None, {"order_id": "order-1"}),
    ]

    with pytest.raises(ValueError, match="duplicate CDC event"):
        validate_events(events)
