
# Real-Time CDC Data Pipeline – Architecture

## 1. Project Overview

This project implements a real-time Change Data Capture (CDC) pipeline using PostgreSQL, Debezium, Apache Kafka, and Python.

It captures database changes from a PostgreSQL source database, publishes those changes to Kafka, processes the events using a Python consumer, and stores the latest order records in a separate analytics database.

## 2. Architecture

```mermaid
flowchart TD
    A[Source PostgreSQL Database]
    B[Debezium Connector]
    C[Apache Kafka]
    D[Python CDC Consumer]
    E[Event Processor]
    F[Analytics PostgreSQL Database]

    A -->|Database changes| B
    B -->|CDC events| C
    C -->|Order events| D
    D --> E
    E -->|Processed records| F
```

## 3. Technology Components

| Component | Technology | Responsibility |
|---|---|---|
| Source Database | PostgreSQL 16 | Stores customer and order data |
| CDC Connector | Debezium 2.7 | Captures database changes |
| Streaming Platform | Apache Kafka 3.9 | Transfers CDC events |
| Kafka Integration | Kafka Connect | Runs the Debezium connector |
| Processing | Python 3.11 | Processes CDC events |
| Kafka Client | Confluent Kafka Python | Consumes Kafka messages |
| Destination Database | PostgreSQL 16 | Stores processed records |
| Containerization | Docker Compose | Runs infrastructure services |
| Testing | Pytest | Validates event processing |

## 4. Data Flow

1. Customer and order records are stored in the source PostgreSQL database.
2. Debezium monitors database changes using PostgreSQL logical replication.
3. Debezium captures inserts, updates, and deletes.
4. Kafka Connect publishes CDC events to Kafka topics.
5. The Python consumer subscribes to the orders topic.
6. The event processor extracts the required order information.
7. The processed data is inserted, updated, or deleted in the analytics database.
8. Kafka messages are committed after successful database processing.

## 5. CDC Operations

| Operation | Description |
|---|---|
| c | New record created |
| u | Existing record updated |
| r | Initial snapshot record |
| d | Existing record deleted |

The pipeline uses an upsert operation to prevent duplicate order records.

## 6. Database Design

### Source Database: ecommerce

**customers**
- customer_id
- customer_name
- email
- city
- created_at

**orders**
- order_id
- customer_id
- product_name
- amount
- order_status
- updated_at

### Analytics Database: analytics

**cdc_orders**
- order_id
- customer_id
- product_name
- amount
- order_status
- updated_at
- source_operation
- source_timestamp
- processed_at

## 7. Service Endpoints

| Service | Local Endpoint |
|---|---|
| Source PostgreSQL | localhost:5434 |
| Analytics PostgreSQL | localhost:5435 |
| Kafka External Listener | localhost:29092 |
| Kafka Connect REST API | localhost:8083 |
| Kafka UI | http://localhost:8085 |

## 8. Reliability and Data Handling

- Kafka consumer offset commits are performed after successful database processing.
- PostgreSQL upsert logic maintains the latest order state.
- Database indexes support customer and order-status queries.
- Python logging records pipeline activity and processing errors.
- Automated tests validate event processing and timestamp conversion.

## 9. Project Outcome

The project demonstrates an end-to-end CDC workflow that transfers database changes into an analytics database through a streaming architecture.
