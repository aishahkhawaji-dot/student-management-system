import sqlite3

# ------------------ إنشاء الجداول ------------------
def create_table():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE,
            name TEXT,
            math INTEGER,
            science INTEGER,
            english INTEGER,
            user_id INTEGER
        )
    ''')

    conn.commit()
    conn.close()


# ------------------ Users ------------------
def add_user(username, password, role):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("""
        INSERT OR IGNORE INTO users (username, password, role)
        VALUES (?, ?, ?)
    """, (username, password, role))

    conn.commit()
    conn.close()


def login_user(username, password):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("""
        SELECT * FROM users WHERE username=? AND password=?
    """, (username, password))

    user = c.fetchone()
    conn.close()
    return user


# ------------------ Students ------------------
def insert_student(student_id, name, math, science, english):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("""
        INSERT INTO students (student_id, name, math, science, english, user_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (student_id, name, math, science, english, None))

    conn.commit()
    conn.close()


def get_all_students():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("SELECT * FROM students")
    data = c.fetchall()

    conn.close()
    return data


def get_student_by_id(student_id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
    data = c.fetchone()

    conn.close()
    return data


def update_student(student_id, math, science, english):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("""
        UPDATE students
        SET math=?, science=?, english=?
        WHERE student_id=?
    """, (math, science, english, student_id))

    conn.commit()
    conn.close()


def delete_student(student_id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("DELETE FROM students WHERE student_id=?", (student_id,))

    conn.commit()
    conn.close()