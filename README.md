# Student Marks & Attendance Analyzer

A simple beginner project built using **Python** and **SQL (SQLite)**.

## What It Does
1. Loads student details (`students.csv`) and subject marks (`marks.csv`) into a SQLite database.
2. Uses basic SQL queries (`SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `ORDER BY`, `LIMIT`) to find:
   - Overall class summary (min, max, average marks)
   - Average marks for each subject
   - Top 3 students
   - Students scoring below 40 in any subject
   - Students with attendance below 75%
3. Saves the final ranking to `student_report.csv`.

## How to Run
```bash
python analyze_students.py
```
