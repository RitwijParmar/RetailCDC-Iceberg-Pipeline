from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable

from retail_cdc.models import CDCEvent


@dataclass(frozen=True)
class ApplyStats:
    processed: int
    inserted_or_updated: int
    deleted: int
    stale_skipped: int
    final_rows: int


def apply_cdc_events(events: Iterable[CDCEvent]) -> tuple[dict[str, dict[str, Any]], ApplyStats]:
    current_state: dict[str, dict[str, Any]] = {}
    last_lsn: dict[str, int] = {}
    processed = 0
    upserts = 0
    deletes = 0
    stale = 0

    for event in events:
        processed += 1
        previous_lsn = last_lsn.get(event.key, -1)
        if event.source_lsn < previous_lsn:
            stale += 1
            continue

        last_lsn[event.key] = event.source_lsn
        if event.is_delete:
            current_state.pop(event.key, None)
            deletes += 1
            continue

        row = dict(event.payload)
        row["_source_lsn"] = event.source_lsn
        row["_event_ts"] = event.event_ts
        row["_cdc_op"] = event.op
        current_state[event.key] = row
        upserts += 1

    stats = ApplyStats(
        processed=processed,
        inserted_or_updated=upserts,
        deleted=deletes,
        stale_skipped=stale,
        final_rows=len(current_state),
    )
    return current_state, stats
