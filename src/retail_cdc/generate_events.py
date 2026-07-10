from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone

from retail_cdc.models import CDCEvent


def generate_order_events(total_events: int, key_count: int, seed: int = 7) -> list[CDCEvent]:
    rng = random.Random(seed)
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    events: list[CDCEvent] = []
    for idx in range(total_events):
        order_number = rng.randint(1, key_count)
        order_id = f"order-{order_number:07d}"
        op = "d" if idx % 20 == 0 and idx > key_count else ("u" if idx >= key_count else "c")
        event_ts = start + timedelta(seconds=idx)
        amount = round(10 + rng.random() * 240, 2)
        before = {"order_id": order_id} if op == "d" else None
        after = None
        if op != "d":
            after = {
                "order_id": order_id,
                "customer_id": f"cust-{rng.randint(1, key_count // 3 + 1):07d}",
                "store_id": f"store-{rng.randint(1, 350):04d}",
                "order_status": "fulfilled" if idx % 9 else "cancelled",
                "gross_amount": amount,
                "updated_at": event_ts.isoformat(),
            }
        events.append(
            CDCEvent(
                table="orders",
                key=order_id,
                op=op,
                source_lsn=idx + 1,
                event_ts=event_ts.isoformat(),
                before=before,
                after=after,
            )
        )
    return events
