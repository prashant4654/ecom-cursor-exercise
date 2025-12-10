#!/usr/bin/env python3
import csv
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(BASE_DIR, "ecom.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "db", "schema.sql")

TABLE_COLUMNS = {
    "countries": ["country_code", "country_name", "region"],
    "categories": ["category_id", "category_name"],
    "customers": ["customer_id", "first_name", "last_name", "email", "country_code"],
    "products": ["product_id", "product_name", "category_id"],
    "orders": ["order_id", "customer_id", "order_date"],
    "order_items": ["order_item_id", "order_id", "product_id", "quantity", "unit_price"],
    "payments": ["payment_id", "order_id", "payment_date", "payment_method", "payment_status"],
}

LOAD_SEQUENCE = ["countries", "categories", "customers", "products", "orders", "order_items", "payments"]


def load_schema(conn):
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    conn.executescript(schema_sql)


def load_table(cur, table):
    cols = TABLE_COLUMNS[table]
    path = os.path.join(DATA_DIR, f"{table}.csv")
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [tuple(row[col] for col in cols) for row in reader]
    placeholders = ",".join("?" for _ in cols)
    cur.executemany(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({placeholders})", rows)


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        with conn:
            load_schema(conn)
            cur = conn.cursor()
            for table in LOAD_SEQUENCE:
                load_table(cur, table)
    finally:
        conn.close()


if __name__ == "__main__":
    main()

