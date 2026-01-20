import sqlite3

# Connect to database
def connect_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll INTEGER PRIMARY KEY,
            name TEXT,
            course TEXT,
            semester INTEGER,
            phone TEXT
        )
    """)
    conn.commit()
    conn.close()


# CREATE - Add student
def add_student(roll, name, course, semester, phone):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
        (roll, name, course, semester, phone)
    )
    conn.commit()
    conn.close()


# READ - Fetch all students
def get_students():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    return rows


# UPDATE - Update student
def update_student(name, course, semester, phone, roll):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE students
        SET name=?, course=?, semester=?, phone=?
        WHERE roll=?
    """, (name, course, semester, phone, roll))
    conn.commit()
    conn.close()


# DELETE - Delete student
def delete_student(roll):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll=?", (roll,))
    conn.commit()
    conn.close()


# SEARCH - Search student
def search_student(roll):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE roll=?", (roll,))
    row = cursor.fetchone()
    conn.close()
    return row
