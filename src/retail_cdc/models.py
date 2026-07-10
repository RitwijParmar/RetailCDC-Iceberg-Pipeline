from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal


Operation = Literal["c", "u", "d", "r"]


@dataclass(frozen=True)
class CDCEvent:
    table: str
    key: str
    op: Operation
    source_lsn: int
    event_ts: str
    before: dict[str, Any] | None
    after: dict[str, Any] | None

    @property
    def is_delete(self) -> bool:
        return self.op == "d"

    @property
    def payload(self) -> dict[str, Any]:
        if self.is_delete:
            return {}
        return self.after or {}
