### Note that these are the follow up prompts that I used for doing the whole assignment

# Prompt 1st
```
You are a senior data architect designing a production-grade e-commerce analytics system.

Generate synthetic but realistic e-commerce data and save it as CSV files under a folder named `data/`.

Design the data so it conforms to BCNF (Boyce–Codd Normal Form):
- No repeating groups
- No partial dependencies
- No transitive dependencies
- Each determinant is a candidate key

Create the following datasets:

1. customers.csv
   - customer_id (PK)
   - first_name
   - last_name
   - email (unique)
   - country_code

2. countries.csv
   - country_code (PK)
   - country_name
   - region

3. products.csv
   - product_id (PK)
   - product_name
   - category_id

4. categories.csv
   - category_id (PK)
   - category_name

5. orders.csv
   - order_id (PK)
   - customer_id (FK)
   - order_date

6. order_items.csv
   - order_item_id (PK)
   - order_id (FK)
   - product_id (FK)
   - quantity
   - unit_price

7. payments.csv
   - payment_id (PK)
   - order_id (FK)
   - payment_date
   - payment_method
   - payment_status

Generate 50–100 rows per entity.
Ensure referential integrity across all foreign keys.
Generate only the CSV files.
```

# Prompt 2nd
```
You are a senior backend engineer.

Create a production-ready Python script named `load_data.py` that:

1. Creates a SQLite database named `ecom.db`
2. Enables foreign key enforcement explicitly
3. Creates tables using explicit DDL statements that reflect BCNF design
4. Uses appropriate data types, NOT NULL constraints, UNIQUE constraints, and FOREIGN KEY constraints
5. Loads all CSV files from the `data/` directory into their respective tables
6. Uses transactions and commits safely
7. Can be executed with: `python load_data.py`

Order of table creation must respect foreign key dependencies.

Use only standard libraries:
- sqlite3
- csv
- os

Only output the Python code.
```

# Prompt 3rd
```
You are a data architect.

Generate a clear ER diagram for the e-commerce database.

Requirements:
- Show all entities and attributes
- Clearly mark primary keys (PK) and foreign keys (FK)
- Show relationship cardinality (1–N)
- Reflect BCNF structure
- Use Mermaid or PlantUML syntax so the diagram can be rendered from text

Only output the ER diagram code.
```

# Prompt 4th
```
You are a senior analytics engineer.

Write a SQL query that joins the following tables:
customers
countries
orders
order_items
products
categories
payments

The query should return:
- customer_full_name
- country_name
- region
- order_id
- order_date
- product_name
- category_name
- quantity
- unit_price
- order_total (calculated, not stored)
- payment_method
- payment_status

Constraints:
- Include only completed payments
- Orders from the last 90 days
- Compute order_total using SUM(quantity * unit_price)
- Use GROUP BY correctly
- Sort by order_total DESC

Also provide a short explanation of why this query is correct and scalable.

Return ONLY the SQL and explanation.
```

# Prompt 5th: (Master Prompt for cleanup and validating above prompts)
```
You are a senior software engineer performing a final production cleanup and scaffolding pass.

Objectives:
1. Remove any files, scripts, or artifacts not directly related to this e-commerce data pipeline
2. Create all required project files explicitly
3. Ensure the project is review-ready, minimal, and professional

Perform the following actions:

--------------------------------------------------
CLEANUP
--------------------------------------------------
Delete or ignore:
- Temporary files
- Logs
- Cache files
- Editor-specific config files
- Any experimental or unused scripts

--------------------------------------------------
PROJECT STRUCTURE
--------------------------------------------------
Create the following structure exactly:

ecom-cursor-exercise/
├── data/
│   ├── customers.csv
│   ├── countries.csv
│   ├── products.csv
│   ├── categories.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
├── db/
│   ├── schema.sql
│   └── queries.sql
├── diagrams/
│   └── er_diagram.mmd
├── load_data.py
├── README.md
└── .gitignore

--------------------------------------------------
FILE CONTENT REQUIREMENTS
--------------------------------------------------

1. CSV FILES (data/)
Generate realistic synthetic data (50–100 rows per file) adhering to BCNF design and referential integrity.

2. schema.sql
- Explicit CREATE TABLE statements
- PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL constraints
- BCNF-compliant schema
- Foreign keys enforced

3. load_data.py
- Creates SQLite database `ecom.db`
- Enables foreign keys
- Executes schema.sql
- Loads all CSV data into tables
- Uses transactions and safe commits
- Executable via `python load_data.py`

4. queries.sql
- Contains at least one advanced analytics query that:
  - Joins customers, countries, orders, order_items, products, categories, payments
  - Filters completed payments
  - Orders within last 90 days
  - Computes order total dynamically

5. er_diagram.mmd
- Mermaid ER diagram
- Shows entities, attributes, PKs, FKs
- Indicates relationships and cardinality
- Reflects BCNF structure

6. README.md
- Professional and concise
- Explains:
  - System design
  - BCNF normalization decisions
  - How to run the pipeline
  - How to run SQL queries
  - Tools used (Cursor IDE)

7. .gitignore
Ignore:
- *.db
- __pycache__/
- *.log
- .env
- OS-specific files

--------------------------------------------------
OUTPUT RULES
--------------------------------------------------
- Create all files with complete content
- Do not explain steps
- Do not summarize
- Do not omit any required file
- Assume execution inside Cursor IDE
```

# Prompt 6th
```
You are a senior analytics engineer working with a BCNF-normalized e-commerce SQLite database.

Generate a set of advanced, production-ready SQL queries that demonstrate data modeling, analytics, and data quality best practices.

Using the following tables:
- customers
- countries
- orders
- order_items
- products
- categories
- payments

Create 6 SQL queries with clear commented headers for each:

1. Customer Revenue Summary  
   - Total orders, total revenue, first and last order date per customer  
   - Include only completed payments  

2. Top Products by Revenue  
   - Top 10 products by total revenue  
   - Calculate revenue using quantity * unit_price  

3. Revenue by Geography  
   - Revenue and order counts by country and region  

4. Order-Level Detail  
   - Detailed order line items for the last 90 days  
   - Include customer name, product, category, line total  

5. Payment Method Performance  
   - Revenue and transaction count per payment method  

6. Data Quality Checks  
   - Orders without order_items  
   - Payments without valid orders  
   - Products that have never been sold  

Constraints:
- Use only SQL compatible with SQLite
- Do not rely on stored derived fields
- Use proper JOINs and GROUP BY clauses
- Include SQL comments explaining each query
- Output ONLY the SQL code

Assume foreign keys and BCNF normalization are enforced.
```