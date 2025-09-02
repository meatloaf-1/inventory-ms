import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "dev-secret-change-me"

DB_PATH = Path("data/products.db")
DB_PATH.parent.mkdir(exist_ok=True)

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def ensure_schema():
    with get_conn() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            quantity integer required,
            price decimal required
            );
        """)

ensure_schema()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/inventory", methods=["GET", "POST"])
def inventory():
    if request.method == "POST":
        product_name = (request.form.get("product_name") or "").strip()
        quantity = (request.form.get("quantity") or "").strip()
        price = (request.form.get("price") or "").strip()

        if not product_name:
            flash("Product name is required.", "error")
            return redirect(url_for("inventory"))

        try:
            with get_conn() as conn:
                conn.execute(
                    "INSERT INTO products(product_name, quantity, price) VALUES (?, ?, ?)",
                    (product_name, quantity if quantity else None , price),
                )
                conn.commit()
            flash("Product added successfully.", "success")
        except Exception as ex:
            flash(f"Error: {ex}", "error")

        return redirect(url_for("inventory"))

    with get_conn() as conn:
        rows = conn.execute(
            "SELECT product_id, product_name, quantity, price FROM products ORDER BY product_id DESC"
        ).fetchall()
    return render_template("inventory.html", products=rows)

if __name__== "__main__":
    app.run(debug=True)