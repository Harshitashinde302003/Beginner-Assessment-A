import sys
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
sys.path.insert(0, BASE_DIR)

from database import engine
from sqlalchemy import text

# SQL file read karo
sql_file_path = os.path.join(os.path.dirname(__file__), "solution4.sql")

with open(sql_file_path, "r") as file:
    sql_query = file.read()

# Execute SQL
with engine.connect() as conn:
    result = conn.execute(text(sql_query))
    conn.commit()

    # agar SELECT query hai to print
    try:
        for row in result:
            print(row)
    except:
        print("Query executed successfully")