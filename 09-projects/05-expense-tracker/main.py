import sqlite3
from datetime import date

def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS expenses "
        "(id INTEGER PRIMARY KEY, day TEXT, category TEXT, amount REAL, note TEXT)"
    )
    return conn

def add(conn, category, amount, note="", day=None):
    conn.execute(
        "INSERT INTO expenses (day, category, amount, note) VALUES (?, ?, ?, ?)",
        (day or date.today().isoformat(), category, amount, note),
    )
    conn.commit()

def summary(conn):
    rows = conn.execute(
        "SELECT category, SUM(amount), COUNT(*) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC"
    ).fetchall()
    total = sum(r[1] for r in rows)
    for category, amount, count in rows:
        print(f"{category:<10} {amount:>9.2f}  {amount / total:>5.0%}  ({count} items)")
    print(f"{'total':<10} {total:>9.2f}")

if __name__ == "__main__":
    conn = connect()
    add(conn, "food", 180.5, "lunch", "2026-12-18")
    add(conn, "travel", 60, "bus pass", "2026-12-18")
    add(conn, "food", 95, "snacks", "2026-12-19")
    add(conn, "books", 450, "python book", "2026-12-19")
    summary(conn)
