# 🌤️ End-to-End Automated Weather ETL Pipeline

An automated, containerized Data Engineering pipeline that extracts historical and real-time hourly weather metrics from the Open-Meteo API, applies cleaning and schema transformation business logic, and loads the data into a relational PostgreSQL data warehouse using an idempotent UPSERT strategy.

## 📐 Architecture & Data Flow

This project implements a standard **Extract, Transform, Load (ETL)** design pattern separated into isolated, testable modules:

```text
[ Open-Meteo REST API ] 
          │
          ▼  (extract.py - Network retries & JSON/Numpy parsing)
  [ Raw Pandas DataFrame ]
          │
          ▼  (transform.py - Schema mapping, type casting & audit logging)
  [ Cleaned Record Dicts ]
          │
          ▼  (load.py - SQLAlchemy ORM & PostgreSQL UPSERT)
 [ PostgreSQL Database ] (Containerized w/ Docker Compose & Healthchecks)