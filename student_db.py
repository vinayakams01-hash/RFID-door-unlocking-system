"""Python + SQLite basics from the internship (Chapter 4): create, insert, select, update.
All data is fictional. Run:  python sqlite_demo/student_db.py
"""
import sqlite3


def setup(con):
    con.execute("""CREATE TABLE IF NOT EXISTS student (
        name TEXT, number TEXT, mail_id TEXT, age INTEGER)""")
    con.execute("DELETE FROM student")
    rows = [
        ("Anil", "0000000001", "anil@example.com", 25),
        ("Riya", "0000000002", "riya@example.com", 25),
        ("Siri", "0000000003", "siri@example.com", 22),
    ]
    con.executemany("INSERT INTO student VALUES (?, ?, ?, ?)", rows)
    con.commit()


def fetch_all(con):
    return con.execute("SELECT * FROM student").fetchall()


def update_student(con, old_name, name, number, mail_id, age):
    # "?" placeholders keep user input safe from SQL injection
    con.execute("UPDATE student SET name=?, number=?, mail_id=?, age=? WHERE name=?",
                (name, number, mail_id, age, old_name))
    con.commit()


if __name__ == "__main__":
    con = sqlite3.connect(":memory:")
    setup(con)
    print("Before:", fetch_all(con))
    update_student(con, "Anil", "Anil Kumar", "0000000001", "anil@example.com", 26)
    print("After: ", fetch_all(con))
    print("Fetch one:", con.execute("SELECT * FROM student").fetchone())
    print("Fetch two:", con.execute("SELECT * FROM student").fetchmany(2))
    con.close()
