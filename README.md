# RetailCDC Iceberg Pipeline

RetailCDC Iceberg Pipeline is an end-to-end change data capture project for retail order data. It models a production-style flow from PostgreSQL OLTP tables into Redpanda topics using the Kafka protocol and Apache Iceberg analytics tables, with deterministic merge semantics, data quality checks, and benchmarked change-apply logic.

The project is designed for data engineering roles where the important signal is not just "I used Kafka," but whether the pipeline handles ordering, deletes, schema contracts, dedupe, late events, and reproducible analytics tables.

## Architecture

```mermaid
flowchart LR
    PG["PostgreSQL orders DB"] --> WAL["Logical replication / WAL"]
    WAL --> DBZ["Debezium connector"]
    DBZ --> KAFKA["Redpanda topics using the Kafka protocol"]
    KAFKA --> SPARK["Spark Structured Streaming"]
    SPARK --> ICEBERG["Apache Iceberg tables"]
    ICEBERG --> GOLD["Gold order, customer, and product marts"]
    SPARK --> DQ["Quality checks and dead-letter records"]
```

## What It Implements

- PostgreSQL customer, product, order, order item, and payment schemas
- Debezium-style CDC message normalization for `c`, `u`, `d`, and snapshot events
- Deterministic last-write-wins merge logic using `source_lsn` and `event_ts`
- Idempotent upsert/delete handling for replayable micro-batches
- Data quality checks for primary keys, null keys, invalid operation codes, and stale updates
- Spark Structured Streaming to Iceberg job skeleton with checkpointing, topic options, and table write strategy
- Local benchmark script that generates synthetic CDC events and measures change-apply throughput
- GitHub Actions CI for unit tests and static checks

## Benchmarked Results

The benchmark is intentionally synthetic and reproducible. It measures the pure CDC change-apply core on generated retail order events so the numbers are defensible in interviews.

Run:

```bash
python scripts/benchmark_cdc_apply.py --events 250000 --keys 50000
```

Latest checked result:

```json
{
  "events": 250000,
  "keys": 50000,
  "duration_seconds": 0.5209,
  "events_per_second": 479976,
  "final_rows": 47181,
  "delete_events": 9999,
  "stale_events_skipped": 0
}
```

Use the benchmark as a local engineering signal, not as a claim about a managed Kafka/Spark cluster.

## Data Contracts

Core CDC envelope:

```json
{
  "op": "c|u|d|r",
  "source_lsn": 18492321,
  "event_ts": "2026-01-10T12:31:04Z",
  "table": "orders",
  "key": "order_id",
  "before": {},
  "after": {}
}
```

Gold outputs:

- `gold_order_facts`
- `gold_customer_lifetime_value`
- `gold_product_sales_daily`
- `gold_payment_reconciliation`

## Repository Layout

```text
configs/                 Debezium connector and Redpanda topic configs
sql/                     OLTP schemas and seed data
src/retail_cdc/          CDC normalization, merge, quality, and Spark sink
scripts/                 Reproducible benchmark
tests/                   Unit tests for merge semantics and quality checks
docs/                    Architecture and benchmark notes
```

## Local Validation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
python scripts/benchmark_cdc_apply.py --events 250000 --keys 50000
```
