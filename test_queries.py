#!/usr/bin/env python3
"""
Test runner to (re)load the database and execute all queries in db/Queries/query*.sql.
Usage: python test_queries.py
"""

import glob
import os
import re
import sqlite3
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ecom.db")
LOAD_SCRIPT = os.path.join(BASE_DIR, "load_data.py")
QUERIES_DIR = os.path.join(BASE_DIR, "db", "Queries")
RESULTS_DIR = os.path.join(BASE_DIR, "result")


def reload_db():
    print("Reloading database via load_data.py ...")
    result = subprocess.run([sys.executable, LOAD_SCRIPT], cwd=BASE_DIR, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr)
        raise SystemExit(f"load_data.py failed with exit code {result.returncode}")


def run_queries():
    query_files = sorted(glob.glob(os.path.join(QUERIES_DIR, "query*.sql")))
    if not query_files:
        raise SystemExit("No query files found.")

    os.makedirs(RESULTS_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        for qf in query_files:
            print(f"\n--- Running {os.path.basename(qf)} ---")
            with open(qf, "r", encoding="utf-8") as f:
                sql = f.read().strip()
            if not sql:
                print("Empty query, skipped.")
                continue
            statements = [stmt.strip() for stmt in sql.split(";") if stmt.strip()]

            # derive result file path based on query number
            match = re.search(r"query(\d+)", os.path.basename(qf), re.IGNORECASE)
            num = match.group(1) if match else os.path.splitext(os.path.basename(qf))[0]
            out_path = os.path.join(RESULTS_DIR, f"query_result_{num}.txt")

            with open(out_path, "w", encoding="utf-8") as out:
                for idx, stmt in enumerate(statements, start=1):
                    cur = conn.execute(stmt)
                    rows = cur.fetchall()
                    col_names = [desc[0] for desc in cur.description] if cur.description else []

                    header = f"Statement {idx}:"
                    out.write(header + "\n")
                    print(header)

                    if col_names:
                        col_line = " | ".join(col_names)
                        out.write(col_line + "\n")
                        print(col_line)
                        if rows:
                            for row in rows:
                                line = " | ".join(str(v) for v in row)
                                out.write(line + "\n")
                                print(line)
                        else:
                            out.write("No rows returned.\n")
                            print("No rows returned.")
                    else:
                        out.write("Query executed (no result set).\n")
                        print("Query executed (no result set).")

                    out.write("\n")
                    print()
    finally:
        conn.close()


def main():
    reload_db()
    run_queries()


if __name__ == "__main__":
    main()

