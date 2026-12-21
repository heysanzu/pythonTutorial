import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript("""
CREATE TABLE teacher (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE course (id INTEGER PRIMARY KEY, title TEXT NOT NULL,
                     teacher_id INTEGER REFERENCES teacher(id));
CREATE TABLE student (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE);
CREATE TABLE enrollment (student_id INTEGER REFERENCES student(id),
                         course_id INTEGER REFERENCES course(id),
                         marks INTEGER,
                         PRIMARY KEY (student_id, course_id));
""")

conn.execute("INSERT INTO teacher VALUES (1, 'Mr. Rao')")
conn.execute("INSERT INTO course VALUES (1, 'Python', 1), (2, 'Databases', 1)")
conn.execute("INSERT INTO student VALUES (1, 'Ana', 'ana@example.com'), (2, 'Raj', 'raj@example.com')")
conn.executemany("INSERT INTO enrollment VALUES (?, ?, ?)", [(1, 1, 88), (1, 2, 75), (2, 1, 64)])

query = """
SELECT s.name, c.title, e.marks, t.name
FROM enrollment e
JOIN student s ON s.id = e.student_id
JOIN course c ON c.id = e.course_id
JOIN teacher t ON t.id = c.teacher_id
ORDER BY s.name, c.title
"""
for row in conn.execute(query):
    print(row)
