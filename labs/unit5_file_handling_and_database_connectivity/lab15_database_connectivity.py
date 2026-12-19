"""
Lab Experiment 15: Connect to a database and retrieve information using SQL commands

AIM
To write a Python program that connects to a database, creates a table,
inserts records and retrieves the required information using SQL
commands.

ALGORITHM
  1. Start.
  2. Import sqlite3 and connect to the database college.db.
  3. Create a cursor and a table student(roll, name, course, marks).
  4. Insert several records using executemany() and commit.
  5. Retrieve (a) all students, (b) students of one course, (c) students scoring above a limit, (d) summary figures.
  6. Close the connection. Stop.

VIVA QUESTIONS
  1. What is the role of a cursor object?
  2. Why is commit() needed after an INSERT statement?
  3. Why should placeholders (?) be used instead of joining strings to build SQL commands?

Run:  python lab15_database_connectivity.py
"""

import sqlite3

# 1. Connect and create table
conn = sqlite3.connect("college.db")
cur = conn.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS student (
                   roll INTEGER PRIMARY KEY,
                   name TEXT,
                   course TEXT,
                   marks REAL)""")

# 2. Insert records
records = [(101, "Asha", "BCA", 88.5),
           (102, "Ravi", "BSc", 72.0),
           (103, "Meena", "BCA", 95.0),
           (104, "Kiran", "BCom", 64.5),
           (105, "Divya", "BSc", 81.0)]
cur.executemany("INSERT OR REPLACE INTO student VALUES (?, ?, ?, ?)", records)
conn.commit()

# 3. Retrieve information
print("(a) All students")
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print("   ", row)

print("\n(b) Students of BSc")
cur.execute("SELECT roll, name FROM student WHERE course = 'BSc'")
for roll, name in cur.fetchall():
    print(f"    {roll} - {name}")

print("\n(c) Students scoring above 80, highest first")
cur.execute("SELECT name, marks FROM student "
            "WHERE marks > 80 ORDER BY marks DESC")
for name, marks in cur.fetchall():
    print(f"    {name:<8}{marks}")

print("\n(d) Course-wise average marks")
cur.execute("SELECT course, COUNT(*), AVG(marks) FROM student GROUP BY course")
for course, count, avg in cur.fetchall():
    print(f"    {course:<6} students={count}  average={avg:.2f}")

conn.close()
print("\nConnection closed.")
