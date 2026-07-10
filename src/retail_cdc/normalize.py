from __future__ import annotations

from typing import Any

from retail_cdc.models import CDCEvent


def normalize_debezium_message(message: dict[str, Any], table: str, key_field: str) -> CDCEvent:
    payload = message.get("payload", message)
    source = payload.get("source", {})
    after = payload.get("after")
    before = payload.get("before")
    op = payload["op"]
    record = after if op != "d" else before
    if not record or record.get(key_field) is None:
        raise ValueError(f"CDC event missing key field {key_field}")
    return CDCEvent(
        table=table,
        key=str(record[key_field]),
        op=op,
        source_lsn=int(source.get("lsn", payload.get("source_lsn", 0))),
        event_ts=str(payload.get("ts_ms") or payload.get("event_ts")),
        before=before,
        after=after,
    )
