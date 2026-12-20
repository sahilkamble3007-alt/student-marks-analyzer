"""Student Marks & Attendance Analyzer (Beginner Python + SQL Project)

What it does:
1. Reads students.csv and marks.csv.
2. Stores the data in a simple SQLite database (students.db).
3. Runs 5 basic SQL queries and prints the results.
4. Saves the student average report to student_report.csv.
"""

import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "students.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"
STUDENTS_CSV = BASE_DIR / "students.csv"
MARKS_CSV = BASE_DIR / "marks.csv"
REPORT_CSV = BASE_DIR / "student_report.csv"


def load_data(conn):
    """Creates tables and loads rows from both CSV files."""
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    with STUDENTS_CSV.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            conn.execute(
                "INSERT INTO students (student_id, name, division, attendance) VALUES (?, ?, ?, ?)",
                (int(row["student_id"]), row["name"], row["division"], int(row["attendance"])),
            )

    with MARKS_CSV.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            conn.execute(
                "INSERT INTO marks (student_id, subject, marks) VALUES (?, ?, ?)",
                (int(row["student_id"]), row["subject"], int(row["marks"])),
            )

    conn.commit()


def run_reports(conn):
    cursor = conn.cursor()

    # 1. Overall summary
    print("\n1. OVERALL CLASS SUMMARY")
    print("-" * 35)
    cursor.execute("""
        SELECT COUNT(DISTINCT student_id), MIN(marks), MAX(marks), ROUND(AVG(marks), 2)
        FROM marks
    """)
    total_students, lowest, highest, avg_marks = cursor.fetchone()
    print(f"Total Students : {total_students}")
    print(f"Lowest Marks   : {lowest}")
    print(f"Highest Marks  : {highest}")
    print(f"Average Marks  : {avg_marks}")

    # 2. Average marks per subject
    print("\n2. AVERAGE MARKS BY SUBJECT")
    print("-" * 35)
    cursor.execute("""
        SELECT subject, ROUND(AVG(marks), 2) AS avg_marks
        FROM marks
        GROUP BY subject
        ORDER BY avg_marks DESC
    """)
    for subject, avg_score in cursor.fetchall():
        print(f"{subject:<10} : {avg_score}")

    # 3. Top 3 students by average marks (uses a simple JOIN)
    print("\n3. TOP 3 STUDENTS")
    print("-" * 35)
    cursor.execute("""
        SELECT s.name, s.division, ROUND(AVG(m.marks), 2) AS avg_marks
        FROM students s
        JOIN marks m ON s.student_id = m.student_id
        GROUP BY s.student_id
        ORDER BY avg_marks DESC
        LIMIT 3
    """)
    for rank, (name, division, avg_score) in enumerate(cursor.fetchall(), start=1):
        print(f"{rank}. {name:<18} (Div {division}) - {avg_score}")

    # 4. Students who failed in any subject (marks < 40)
    print("\n4. STUDENTS NEEDING HELP (Marks < 40)")
    print("-" * 35)
    cursor.execute("""
        SELECT s.name, m.subject, m.marks
        FROM students s
        JOIN marks m ON s.student_id = m.student_id
        WHERE m.marks < 40
        ORDER BY m.marks ASC
    """)
    for name, subject, score in cursor.fetchall():
        print(f"{name:<18} | {subject:<6} | {score}")

    # 5. Students with low attendance (< 75%)
    print("\n5. LOW ATTENDANCE STUDENTS (< 75%)")
    print("-" * 35)
    cursor.execute("""
        SELECT name, division, attendance
        FROM students
        WHERE attendance < 75
        ORDER BY attendance ASC
    """)
    for name, division, att in cursor.fetchall():
        print(f"{name:<18} | Div {division} | {att}%")

    # Save a simple summary CSV report for all students
    cursor.execute("""
        SELECT s.student_id, s.name, s.division, s.attendance, ROUND(AVG(m.marks), 2) AS avg_marks
        FROM students s
        JOIN marks m ON s.student_id = m.student_id
        GROUP BY s.student_id
        ORDER BY avg_marks DESC
    """)
    rows = cursor.fetchall()
    with REPORT_CSV.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["student_id", "name", "division", "attendance", "avg_marks"])
        writer.writerows(rows)

    print(f"\nSaved student summary report to: {REPORT_CSV.name}")


def main():
    conn = sqlite3.connect(DB_PATH)
    try:
        load_data(conn)
        run_reports(conn)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
