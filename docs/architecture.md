# Architecture Notes

This project targets the operational pattern where an OLTP retail order database feeds near-real-time lakehouse analytics.

## CDC Design Choices

- Use PostgreSQL logical replication so updates are captured from WAL rather than periodic table scans.
- Use Debezium envelopes because they preserve before/after state, operation code, source LSN, and event timestamps.
- Use the source LSN as the ordering field for deterministic replay.
- Treat delete records as first-class events, not as missing rows.
- Keep failed or invalid records out of the Iceberg sink and send them to a dead-letter path.
- Use Redpanda as the Kafka-compatible broker so the local stack stays small while preserving the same topic and consumer semantics used by managed Kafka services.

## Iceberg Table Strategy

- Raw CDC events are append-only for replay.
- Current-state Silver tables are merged by primary key.
- Gold marts aggregate by order date, product, store, customer, and payment status.

## Failure Handling

- Duplicate events are rejected by `(table, key, source_lsn)`.
- Stale events are skipped if a newer LSN has already been applied for a key.
- Null primary keys, invalid operation codes, and negative LSNs fail quality checks.
