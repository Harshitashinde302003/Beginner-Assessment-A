import re
import sys
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
sys.path.insert(0, BASE_DIR)

from database import engine
from sqlalchemy import text

# SQL file read karo
sql_file_path = os.path.join(os.path.dirname(__file__), "solution3.sql")

with open(sql_file_path, "r") as file:
    sql_query = file.read()

raw_queries = re.split(r"-- output \d+", sql_query)

queries = []
for q in raw_queries:
    q = q.strip()
    if q and not q.startswith("--"):
        queries.append(q)

# Execute SQL
with engine.connect() as conn:
    for i, query in enumerate(queries, start=1):
        print(f"\n===== OUTPUT {i} =====")

        result = conn.execute(text(query))
        conn.commit()

    # agar SELECT query hai to print
    try:
        for row in result:
            print(row)
    except:
        print("Query executed successfully")