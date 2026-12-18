
import json
import logging
import os

import psycopg2
from confluent_kafka import Consumer, KafkaError

from src.processors.event_processor import process_event

logger = logging.getLogger(__name__)


KAFKA_CONFIG = {
    "bootstrap.servers": os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:29092"),
    "group.id": "realtime-cdc-consumer",
    "auto.offset.reset": "earliest",
    "enable.auto.commit": False,
}

DB_CONFIG = {
    "host": os.getenv("ANALYTICS_DB_HOST", "localhost"),
    "port": int(os.getenv("ANALYTICS_DB_PORT", "5435")),
    "dbname": os.getenv("ANALYTICS_DB_NAME", "analytics"),
    "user": os.getenv("ANALYTICS_DB_USER", "analytics_user"),
    "password": os.getenv("ANALYTICS_DB_PASSWORD", "analytics_password"),
}

TOPIC = "ecommerce.public.orders"


def save_to_database(record):
    """Insert or update an order in the analytics database."""

    connection = psycopg2.connect(**DB_CONFIG)

    try:
        with connection:
            with connection.cursor() as cursor:

                if record["source_operation"] == "d":
                    cursor.execute(
                        "DELETE FROM cdc_orders WHERE order_id = %s",
                        (record["order_id"],),
                    )
                else:
                    cursor.execute(
                        """
                        INSERT INTO cdc_orders (
                            order_id,
                            customer_id,
                            product_name,
                            amount,
                            order_status,
                            updated_at,
                            source_operation,
                            source_timestamp
                        )
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (order_id)
                        DO UPDATE SET
                            customer_id = EXCLUDED.customer_id,
                            product_name = EXCLUDED.product_name,
                            amount = EXCLUDED.amount,
                            order_status = EXCLUDED.order_status,
                            updated_at = EXCLUDED.updated_at,
                            source_operation = EXCLUDED.source_operation,
                            source_timestamp = EXCLUDED.source_timestamp,
                            processed_at = CURRENT_TIMESTAMP
                        """,
                        (
                            record["order_id"],
                            record["customer_id"],
                            record["product_name"],
                            record["amount"],
                            record["order_status"],
                            record["updated_at"],
                            record["source_operation"],
                            record["source_timestamp"],
                        ),
                    )
    finally:
        connection.close()


def run_consumer():
    consumer = Consumer(KAFKA_CONFIG)
    consumer.subscribe([TOPIC])

    logger.info("Listening for CDC events on topic: %s", TOPIC)

    try:
        while True:
            message = consumer.poll(1.0)

            if message is None:
                continue

            if message.error():
                if message.error().code() == KafkaError._PARTITION_EOF:
                    continue

                logger.error("Kafka error: %s", message.error())
                continue

            try:
                event = json.loads(message.value().decode("utf-8"))
                record = process_event(event)

                if record is None:
                    logger.warning("Skipping unsupported or invalid event")
                    consumer.commit(message=message, asynchronous=False)
                    continue

                save_to_database(record)
                consumer.commit(message=message, asynchronous=False)

                logger.info(
                    "Processed order_id=%s operation=%s status=%s",
                    record["order_id"],
                    record["source_operation"],
                    record["order_status"],
                )

            except Exception:
                logger.exception("Failed to process Kafka message")

    except KeyboardInterrupt:
        logger.info("Consumer stopped by user")

    finally:
        consumer.close()
