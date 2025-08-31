import sqlite3
from pathlib import Path

DB=Path("data/inventory.db")
DB.parent.mkdir(exist_ok=True)

schema="""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    sku TEXT NOT NULL UNIQUE,
    price REAL,
    quantity INTEGER,
    category TEXT
);
"""

with sqlite3.connect(DB) as conn:
    conn.execute(schema)
    conn.commit()

print (f"Initialized DB at {DB.resolve()}")