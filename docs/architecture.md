# Architecture Design

This project demonstrates raw, staging, and warehouse layers. It can map to AWS S3 + Glue + Redshift, GCP Cloud Storage + Dataflow + BigQuery, or Azure ADLS + Data Factory + Synapse.

## Enterprise Patterns

- Batch run tracking
- Audit tables
- Data quality gates
- Surrogate keys
- Fact and dimension modeling
- Reporting marts
- Separated ingestion, transformation, load, and quality logic
