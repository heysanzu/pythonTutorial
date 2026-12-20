import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
cur = conn.cursor()

cur.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, price REAL)")
cur.executemany(
    "INSERT INTO books (title, price) VALUES (?, ?)",
    [("Python Basics", 299.0), ("Data Science", 549.5), ("Algorithms", 420.0)],
)
conn.commit()

for row in cur.execute("SELECT * FROM books WHERE price > ? ORDER BY price", (300,)):
    print(row["id"], row["title"], row["price"])

cur.execute("UPDATE books SET price = price * 0.9 WHERE title = ?", ("Algorithms",))
print(cur.execute("SELECT title, ROUND(price, 1) FROM books").fetchall())
print(cur.execute("SELECT COUNT(*), AVG(price) FROM books").fetchone()[:])
conn.close()
