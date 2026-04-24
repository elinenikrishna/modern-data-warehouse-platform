# Modern Data Warehouse Platform

Enterprise-style data engineering project demonstrating a complete analytics warehouse using Python, SQL, dimensional modeling, data quality checks, and automated ETL orchestration.

> Portfolio-grade simulation project designed to show production-style warehouse architecture without exposing private client data.

## Business Problem
Operational data usually arrives from many systems such as customers, accounts, transactions, payments, products, and merchants. The data has inconsistent formats, missing values, duplicates, invalid statuses, and reporting delays.

This project standardizes raw operational data into clean, analytics-ready dimensional models for reporting, dashboards, audit checks, and business decision-making.

## Architecture

```text
Raw CSV Sources -> Bronze Raw Tables -> Silver Standardization -> Gold Star Schema -> BI / Analytics
```

## What This Demonstrates
- End-to-end ETL pipeline design
- Bronze, silver, and gold warehouse layers
- Star schema modeling
- Fact and dimension table design
- Python-based ETL orchestration
- SQL DDL and reporting marts
- Data quality validation framework
- Incremental load design pattern
- Audit logging and batch run metadata
- Enterprise-style folder structure
- CI-ready testing structure

## Tech Stack
Python, SQL, Pandas, SQLite, dimensional modeling, data quality checks, pytest, GitHub Actions.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.etl.run_pipeline
python -m src.quality.run_quality_checks
pytest
```

## Output
- `warehouse.db` local warehouse database
- `logs/pipeline_run.log` pipeline logs
- `reports/data_quality_report.json` quality report

## Future Enhancements
- Replace SQLite with Snowflake, BigQuery, or Redshift
- Add Airflow DAG orchestration
- Add dbt models and tests
- Add Docker Compose setup
- Add Power BI or Tableau dashboard screenshots
- Add Kafka streaming ingestion
- Add cloud deployment using AWS Glue, GCP Dataflow, or Azure Data Factory
