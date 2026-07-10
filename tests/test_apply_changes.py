from retail_cdc.apply_changes import apply_cdc_events
from retail_cdc.models import CDCEvent


def test_apply_cdc_events_handles_upsert_delete_and_stale_events():
    events = [
        CDCEvent("orders", "order-1", "c", 10, "2026-01-01T00:00:00Z", None, {"order_id": "order-1", "gross_amount": 21.0}),
        CDCEvent("orders", "order-1", "u", 12, "2026-01-01T00:00:01Z", None, {"order_id": "order-1", "gross_amount": 25.0}),
        CDCEvent("orders", "order-1", "u", 11, "2026-01-01T00:00:02Z", None, {"order_id": "order-1", "gross_amount": 19.0}),
        CDCEvent("orders", "order-2", "c", 13, "2026-01-01T00:00:03Z", None, {"order_id": "order-2", "gross_amount": 40.0}),
        CDCEvent("orders", "order-1", "d", 14, "2026-01-01T00:00:04Z", {"order_id": "order-1"}, None),
    ]

    state, stats = apply_cdc_events(events)

    assert set(state) == {"order-2"}
    assert stats.processed == 5
    assert stats.inserted_or_updated == 3
    assert stats.deleted == 1
    assert stats.stale_skipped == 1
    assert stats.final_rows == 1
