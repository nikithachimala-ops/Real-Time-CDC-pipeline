
from dotenv import load_dotenv

# Load environment variables before importing the consumer.
load_dotenv()

from src.utils.logger import setup_logger
from src.consumers.cdc_consumer import run_consumer


def main():
    logger = setup_logger()

    logger.info("Starting Real-Time CDC Data Pipeline")
    logger.info("Source: PostgreSQL")
    logger.info("Streaming platform: Apache Kafka")
    logger.info("CDC connector: Debezium")
    logger.info("Destination: Analytics PostgreSQL")

    try:
        run_consumer()
    except KeyboardInterrupt:
        logger.info("Pipeline stopped")
    except Exception:
        logger.exception("Pipeline failed")
        raise


if __name__ == "__main__":
    main()
