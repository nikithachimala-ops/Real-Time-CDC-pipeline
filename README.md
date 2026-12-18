
# Real-Time CDC Data Pipeline

An end-to-end real-time Change Data Capture (CDC) pipeline that captures PostgreSQL database changes using Debezium, streams events through Apache Kafka, processes them with Python, and maintains updated records in a separate PostgreSQL analytics database.

## Architecture

```mermaid
flowchart LR
    A[PostgreSQL Source] --> B[Debezium]
    B --> C[Apache Kafka]
    C --> D[Python Consumer]
    D --> E[Event Processor]
    E --> F[PostgreSQL Analytics]
```

## Key Features

- Captures database inserts, updates, and deletes.
- Uses PostgreSQL logical replication for Change Data Capture.
- Streams database events through Apache Kafka.
- Processes Debezium events using Python.
- Handles initial snapshots and incremental changes.
- Uses PostgreSQL UPSERT operations to maintain the latest records.
- Commits Kafka offsets after successful database processing.
- Includes automated unit tests and SQL validation queries.
- Runs infrastructure services using Docker Compose.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python 3.11, SQL |
| Databases | PostgreSQL 16 |
| Change Data Capture | Debezium 2.7 |
| Streaming | Apache Kafka 3.9 |
| Integration | Kafka Connect |
| Python Libraries | confluent-kafka, psycopg2, python-dotenv |
| Containerization | Docker, Docker Compose |
| Testing | Pytest |

## Project Structure

```text
Real-Time-CDC-Data-Pipeline/
│
├── config/
├── connectors/
│   └── postgres-connector.json
│
├── database/
│   ├── init/
│   │   ├── 01_source.sql
│   │   └── 02_analytics.sql
│   └── sql/
│       └── 03_validation.sql
│
├── docs/
│   └── architecture.md
│
├── logs/
│
├── src/
│   ├── consumers/
│   │   └── cdc_consumer.py
│   ├── processors/
│   │   └── event_processor.py
│   ├── utils/
│   │   └── logger.py
│   └── main.py
│
├── tests/
│   └── test_processor.py
│
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Data Flow

1. PostgreSQL stores customer and order records.
2. Debezium captures database changes.
3. Kafka Connect publishes CDC events to Kafka topics.
4. A Python consumer reads the order events.
5. The event processor extracts and transforms the event data.
6. Processed records are written into the analytics PostgreSQL database.
7. Kafka offsets are committed after successful database processing.

## Setup and Execution

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Real-Time-CDC-Data-Pipeline.git
cd Real-Time-CDC-Data-Pipeline
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local `.env` file using `.env.example` as a template.

Update the database connection details if required.

### 5. Start the infrastructure

```powershell
docker compose up -d
```

Wait until both PostgreSQL containers report healthy.

### 6. Register the Debezium connector

```powershell
Invoke-RestMethod -Uri "http://localhost:8083/connectors" -Method Post -ContentType "application/json" -InFile ".\connectors\postgres-connector.json"
```

### 7. Start the Python consumer

```powershell
python -m src.main
```

### 8. Verify the analytics records

```powershell
docker exec cdc-analytics-db psql -U analytics_user -d analytics -c "SELECT order_id, product_name, amount, order_status, source_operation FROM cdc_orders ORDER BY order_id;"
```

## Running Tests

```powershell
python -m pytest tests/ -v
```

## Monitoring

- Kafka UI: http://localhost:8085
- Kafka Connect REST API: http://localhost:8083
- Kafka order topic: `ecommerce.public.orders`
- Application logs: `logs/cdc_pipeline.log`

## Project Validation

The pipeline was tested with initial PostgreSQL snapshots and live order updates.

Verified behavior includes:
- Initial order records transferred to the analytics database.
- Live order-status changes captured through Debezium.
- Kafka events consumed and processed by Python.
- Updated records reflected in the analytics database.
- Six automated processor tests passing.

## Future Improvements

- Add dead-letter queue handling for failed events.
- Implement retry and backoff mechanisms.
- Add monitoring and alerting.
- Introduce automated integration testing.
- Extend CDC processing to additional database tables.

## Author

**Nikitha Chimala**

Aspiring Data Engineer | Python | SQL | Apache Kafka | PostgreSQL | Apache Spark
