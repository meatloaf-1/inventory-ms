import sqlite3
from pathlib import Path
from flask import Flask,render_template,request,redirect,url_for,flash

app=Flask(__name__)
app.secret_key="dev-secret-change-me"

DB_PATH=Path("data/inventory.db")
DB_PATH.parent.mkdir(exist_ok=True)

def get_conn():
    conn=sqlite3.connect(DB_PATH)
    conn.row_factory=sqlite3.Row
    return conn

with get_conn() as _c:
    _c.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            sku TEXT NOT NULL UNIQUE,
            price REAL,
            quantity INTEGER,
            category TEXT
        );
    """)
    _c.commit()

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
    if request.method=="POST":
        name=(request.form.get("name") or "").strip()
        sku=(request.form.get("sku") or "").strip()
        price=request.form.get("price") or None
        qty=request.form.get("quantity") or None
        cat=(request.form.get("category") or "").strip()

        if not name or not sku:
            flash("Name and SKU are required.","error")
            return redirect(url_for("inventory"))
        
        try:
            price=float(price) if price not in (None,"",) else None
        except ValueError:
            flash ("Price must be a number.","error")
            return redirect(url_for("inventory"))
        
        try:
            with get_conn() as conn:
                conn.execute(
                    "INSERT INTO products(name,sku,price,quantity,category) VALUES (?,?,?,?,?)",
                    (name,sku,price,qty,cat or None),
                )
                conn.commit()
            flash("Product added.","success")
        except sqlite3.IntegrityError:
            flash("SKU already exists. Use an unique SKU.","error")
        except Exception as ex:
            flash(f"Error: {ex}","error")

        return redirect(url_for("inventory"))
    
    with get_conn() as conn:
        rows=conn.execute(
            "SELECT id,name,sku,price,quantity,category FROM products ORDER BY id DESC"
        ).fetchall()
    return render_template("inventory.html",product=rows)

if __name__=="__main__":
    app.run(debug=True)