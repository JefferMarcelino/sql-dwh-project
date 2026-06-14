# SQL Data Warehouse (DWH) Project

This repository contains a lightweight SQL Data Warehouse (DWH) implementation developed as part of a Data Engineering study journey, adapted from the tutorial **["Data Warehouse Project from Scratch"](https://www.youtube.com/watch?v=9GVqKuTVANE)**.

---

## Architecture & Data Flow

The project implements a classic **Medallion Architecture** using three distinct database schemas:

```mermaid
graph TD
    A[source_crm CSVs] -->|Python / Pandas| B[(Bronze Schema)]
    C[source_erp CSVs] -->|Python / Pandas| B
    B -->|SQL Cleaning & Casting| D[(Silver Schema)]
    D -->|SQL Modeling & Views| E[(Gold Schema / Star Schema)]
    
    subgraph Gold Schema
        E --> F[dim_customers]
        E --> G[dim_products]
        E --> H[fact_sales]
    end
```

### Medallion Layers
1. **Bronze (Raw Ingestion)**: Ingests raw data directly from CSV files from both ERP and CRM systems into PostgreSQL tables without changes.
2. **Silver (Cleaned & Standardized)**: Applies cleaning logic such as trimming whitespace, standardizing categorical values (e.g., mapping gender/marital status codes), validating date columns, and de-duplicating records.
3. **Gold (Analytical / Dimensional Modeling)**: Creates the business-level dimension and fact views (`dim_customers`, `dim_products`, `fact_sales`) arranged in a star schema configuration ready for BI/analytics.

---

## Key Differences from the Original Tutorial

While the original tutorial is built around **Microsoft SQL Server (T-SQL)** and manual tools or SQL Server-specific agents, this project has been modernized and adapted to use:

* **PostgreSQL Engine**: Fully migrated from SQL Server to PostgreSQL, adopting Postgres-compatible SQL syntax.
* **Python Orchestration Pipeline**: Uses Python (`Pandas` & `SQLAlchemy`) under `etl/` to programmatically load the bronze tables and sequence SQL transformation scripts instead of using SQL Server stored procedures or graphical import wizards.
* **Environment-driven Config**: Credentials and connection parameters are managed via a `.env` file instead of hardcoded connection strings.

---

## Project Structure

```bash
├── datasets/             # Raw source CSV data files (CRM and ERP)
├── etl/                  # Python ETL orchestration scripts
│   ├── db.py             # Database engine builder via SQLAlchemy
│   ├── load_bronze.py    # Python-based bronze ingestion script
│   ├── load_silver.py    # Executes cleaning SQL scripts for the silver layer
│   ├── load_gold.py      # Executes modeling SQL scripts for the gold layer
│   └── pipeline.py       # Main orchestrator script to run the entire ETL flow
├── scripts/              # SQL transformation scripts
│   ├── init_database.sql # Initializes schemas (bronze, silver, gold)
│   ├── silver/           # DDL and ETL cleaning scripts for silver tables
│   └── gold/             # Star-schema views for gold modeling
├── requirements.txt      # Python libraries & dependencies
└── .env                  # Local database configuration parameters
```
