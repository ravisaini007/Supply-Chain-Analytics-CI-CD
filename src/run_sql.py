
import pandas as pd
from pathlib import Path
from sqlalchemy import text

from .database import engine

BASE_DIR = Path(__file__).resolve().parent.parent

SQL_FILE = BASE_DIR / "sql" / "06_regional_performance.sql"

print("Database connection established!")
print("SQL file:", SQL_FILE)

if not SQL_FILE.exists():
    raise FileNotFoundError(f"SQL file not found: {SQL_FILE}")

with open(SQL_FILE, "r", encoding="utf-8") as file:
    sql_content = file.read()

queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print("Total queries found:", len(queries))

with engine.connect() as connection:

    for index, query in enumerate(queries, start=1):

        print(f"\n{'=' * 50}")
        print(f"QUERY {index}")
        print("=" * 50)

        result = pd.read_sql_query(text(query), connection)

        print(result.to_string(index=False))

print("\nAnalysis R completed!")
