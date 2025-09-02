import sqlite3
from pathlib import Path

DB_PATH = Path("data/products.db")
DB_PATH.parent.mkdir(exist_ok=True)

schema = """
CREATE TABLE IF NOT EXISTS products (
  product_id INTEGER PRIMARY KEY AUTOINCREMENT,
  product_name TEXT NOT NULL,
  quantity integer required,
  price decimal required
);
"""

with sqlite3.connect(DB_PATH) as conn:
    cur = conn.cursor()
    cur.execute(schema)
    conn.commit()

print(f"Initialized DB at {DB_PATH.resolve()}")