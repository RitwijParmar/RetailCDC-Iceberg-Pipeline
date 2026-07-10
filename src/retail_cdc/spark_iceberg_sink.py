from __future__ import annotations


def build_spark_submit_command(
    kafka_bootstrap: str,
    topic: str,
    checkpoint_path: str,
    iceberg_table: str,
) -> list[str]:
    return [
        "spark-submit",
        "--packages",
        "org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.6.1",
        "jobs/stream_orders_to_iceberg.py",
        "--kafka-bootstrap",
        kafka_bootstrap,
        "--topic",
        topic,
        "--checkpoint-path",
        checkpoint_path,
        "--iceberg-table",
        iceberg_table,
    ]
