from flask import Flask, render_template, request
import sqlite3


app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("ipts.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receiver TEXT NOT NULL,
            amount REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html", platform_name = "IPTS", year=2026)

@app.route("/about")
def about():
    return "IPTS is a payment platform built with Python."



@app.route("/submit", methods=["POST"])
def submit():
    receiver = request.form.get("receiver")
    amount = request.form.get("amount")
    conn = sqlite3.connect("ipts.db")
    conn.execute("INSERT INTO payments(receiver,amount) VALUES (?,?)", (receiver,amount))
    conn.commit()
    conn.close()
    return f"Payment of ${amount} sent to {receiver}."



@app.route("/payments")
def payments():
    conn = sqlite3.connect("ipts.db")
    rows = conn.execute("SELECT id, receiver, amount, created_at FROM payments ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("payments.html", payments=rows)


if __name__ == "__main__":
    app.run(port=5005, debug=True)