from __future__ import annotations

from retail_cdc.models import CDCEvent


VALID_OPS = {"c", "u", "d", "r"}


def validate_events(events: list[CDCEvent]) -> None:
    seen = set()
    for event in events:
        if event.op not in VALID_OPS:
            raise ValueError(f"invalid CDC op: {event.op}")
        if not event.key:
            raise ValueError("empty CDC key")
        if event.source_lsn < 0:
            raise ValueError("negative source_lsn")
        identity = (event.table, event.key, event.source_lsn)
        if identity in seen:
            raise ValueError(f"duplicate CDC event: {identity}")
        seen.add(identity)
