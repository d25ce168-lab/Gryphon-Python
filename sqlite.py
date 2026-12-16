
import sqlite3

with sqlite3.connect("college.db") as connection:

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            course TEXT NOT NULL
        )
    """)

    print("Table created successfully!")

    cursor.execute(
        "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
        ("Amit", "amit@example.com", "Python")
    )

    print("Student inserted successfully!")

    cursor.execute("SELECT * FROM students")

    for row in cursor.fetchall():
        print(row)
