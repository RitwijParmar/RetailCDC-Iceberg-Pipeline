from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from retail_cdc.apply_changes import apply_cdc_events
from retail_cdc.generate_events import generate_order_events
from retail_cdc.quality import validate_events


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--events", type=int, default=250_000)
    parser.add_argument("--keys", type=int, default=50_000)
    parser.add_argument("--output", default="docs/benchmark_results.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    events = generate_order_events(args.events, args.keys)
    validate_events(events)
    start = time.perf_counter()
    _, stats = apply_cdc_events(events)
    duration = time.perf_counter() - start
    result = {
        "events": args.events,
        "keys": args.keys,
        "duration_seconds": round(duration, 4),
        "events_per_second": int(args.events / duration),
        "final_rows": stats.final_rows,
        "delete_events": stats.deleted,
        "stale_events_skipped": stats.stale_skipped,
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
