# E-Commerce Analytics Pipeline (Cursor Exercise)

## System Design
- SQLite warehouse (`ecom.db`) loaded from BCNF-aligned CSVs in `data/`.
- Schema managed via `db/schema.sql`; data loaded with `load_data.py`.
- Analytics SQL use-cases in `db/Queries/query1.sql`–`query6.sql`.
- ER diagram in `diagrams/er_diagram.mmd`.
- Built and tested inside Cursor IDE.

## Folder Structure
```bash
.
├── README.md
├── data
│   ├── categories.csv
│   ├── countries.csv
│   ├── customers.csv
│   ├── order_items.csv
│   ├── orders.csv
│   ├── payments.csv
│   └── products.csv
├── db
│   ├── Queries
│   │   ├── query1.sql
│   │   ├── query2.sql
│   │   ├── query3.sql
│   │   ├── query4.sql
│   │   ├── query5.sql
│   │   └── query6.sql
│   └── schema.sql
├── diagrams
│   ├── ERDiagram.png
│   ├── ER_Diagram.png
│   └── er_diagram.mmd
├── .gitignore
├── prompts.md # Containg the whole step of prompts that I have used
├── test_queries.py # To test the queries or run the queries it also executes the load_data.py
├── ecom.db # After the execution of `python load_data.py` command
└── load_data.py
```

## BCNF Normalization
- Determinants are candidate keys: `country_code`, `category_id`, `product_id`, `customer_id`, `order_id`, `order_item_id`, `payment_id`.
- No transitive or partial dependencies: lookup attributes live in their own tables; references use foreign keys with NOT NULL and UNIQUE where appropriate (e.g., `email`).
- Referential integrity enforced via `PRAGMA foreign_keys=ON` and FK constraints.

## Run the Pipeline
1. Ensure Python 3 and SQLite available.
2. From `ecom-cursor-exercise/`: `python load_data.py`
   - Executes schema, recreates tables, loads all CSVs in dependency order within a transaction.
3. Inspect data: `sqlite3 ecom.db ".tables"` or run analytics queries below.

## Run SQL Queries
- Ad-hoc: `sqlite3 ecom.db "<your SQL here>"`
- Use-case queries (all assume completed payments where relevant):
  - `db/Queries/query1.sql` — Customer order summary (totals, revenue, first/last order).
  - `db/Queries/query2.sql` — Top products by revenue (qty * price, top 10).
  - `db/Queries/query3.sql` — Revenue by country and region.
  - `db/Queries/query4.sql` — Order-level detail (last 90 days, line totals).
  - `db/Queries/query5.sql` — Payment method performance (transactions, revenue).
  - `db/Queries/query6.sql` — Data quality checks (orphans and unsold products).
- Example execution: `sqlite3 ecom.db < db/Queries/query1.sql`
- Reload database from CSVs: `python load_data.py`

## Tools
- Python stdlib (`sqlite3`, `csv`, `os`) for ingestion.
- Cursor IDE for authoring, review, and ER visualization.

