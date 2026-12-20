-- Student Marks & Attendance Analyzer
-- Simple 2-table database using SQLite.

DROP TABLE IF EXISTS marks;
DROP TABLE IF EXISTS students;

CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name       TEXT,
    division   TEXT,
    attendance INTEGER
);

CREATE TABLE marks (
    student_id INTEGER,
    subject    TEXT,
    marks      INTEGER,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);
