"""
database.py
Manages SQLite connection, table creation, and CRUD operations.
"""
import sqlite3
from contextlib import contextmanager
from typing import List, Optional, Tuple

DATABASE_NAME = "school_management.db"


class DatabaseManager:
    def __init__(self, db_name: str = DATABASE_NAME):
        self.db_name = db_name
        self.create_tables()

    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()

    def create_tables(self) -> None:
        with self.get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS learners (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    surname TEXT NOT NULL,
                    date_of_birth TEXT NOT NULL,
                    grade TEXT NOT NULL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS subjects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    subject_code TEXT NOT NULL UNIQUE,
                    subject_title TEXT NOT NULL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS teachers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    email TEXT,
                    phone TEXT,
                    qualification TEXT,
                    subject_id INTEGER NOT NULL,
                    FOREIGN KEY (subject_id) REFERENCES subjects(id)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS next_of_kin (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    learner_id INTEGER NOT NULL,
                    name TEXT NOT NULL,
                    relationship TEXT,
                    phone TEXT,
                    email TEXT,
                    address TEXT,
                    FOREIGN KEY (learner_id) REFERENCES learners(id)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS exams (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    learner_id INTEGER NOT NULL,
                    subject_id INTEGER NOT NULL,
                    exam_date TEXT,
                    score REAL NOT NULL,
                    max_score REAL,
                    remarks TEXT,
                    FOREIGN KEY (learner_id) REFERENCES learners(id),
                    FOREIGN KEY (subject_id) REFERENCES subjects(id)
                )
            """)

            conn.commit()

    #  LEARNER section
    def add_learner(self, first_name: str, surname: str, dob: str, grade: str) -> int:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO learners (first_name, surname, date_of_birth, grade)
                VALUES (?, ?, ?, ?)
            """, (first_name, surname, dob, grade))
            conn.commit()
            return cursor.lastrowid

    def get_all_learners(self) -> List[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM learners ORDER BY id DESC")
            return cursor.fetchall()

    def get_learner_by_id(self, learner_id: int) -> Optional[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM learners WHERE id = ?", (learner_id,))
            return cursor.fetchone()

    #  SUBJECT SECTION
    def add_subject(self, code: str, title: str) -> int:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO subjects (subject_code, subject_title)
                VALUES (?, ?)
            """, (code, title))
            conn.commit()
            return cursor.lastrowid

    def get_all_subjects(self) -> List[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM subjects ORDER BY id DESC")
            return cursor.fetchall()

    def get_subject_by_id(self, subject_id: int) -> Optional[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM subjects WHERE id = ?", (subject_id,))
            return cursor.fetchone()

    # TEACHER SECTION
    def add_teacher(self, first_name: str, last_name: str, email: str,
                    phone: str, qualification: str, subject_id: int) -> int:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO teachers (first_name, last_name, email, phone, qualification, subject_id)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (first_name, last_name, email, phone, qualification, subject_id))
            conn.commit()
            return cursor.lastrowid

    def get_all_teachers(self) -> List[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT t.*, s.subject_code, s.subject_title
                FROM teachers t
                LEFT JOIN subjects s ON t.subject_id = s.id
                ORDER BY t.id DESC
            """)
            return cursor.fetchall()

    # NEXT OF KIN SECTION
    def add_next_of_kin(self, name: str, phone: str, learner_id: int,
                        relationship: str = "", email: str = "", address: str = "") -> int:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO next_of_kin (learner_id, name, relationship, phone, email, address)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (learner_id, name, relationship, phone, email, address))
            conn.commit()
            return cursor.lastrowid

    def get_all_next_of_kin(self) -> List[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT n.*, l.first_name || ' ' || l.surname AS learner_name
                FROM next_of_kin n
                LEFT JOIN learners l ON n.learner_id = l.id
                ORDER BY n.id DESC
            """)
            return cursor.fetchall()

    # EXAM SECTION
    def add_exam(self, learner_id: int, subject_id: int, exam_date: str,
                 score: float, max_score: float, remarks: str) -> int:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO exams (learner_id, subject_id, exam_date, score, max_score, remarks)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (learner_id, subject_id, exam_date, score, max_score, remarks))
            conn.commit()
            return cursor.lastrowid

    def get_all_exams(self) -> List[sqlite3.Row]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT e.*,
                       l.first_name || ' ' || l.surname AS learner_name,
                       s.subject_code, s.subject_title
                FROM exams e
                LEFT JOIN learners l ON e.learner_id = l.id
                LEFT JOIN subjects s ON e.subject_id = s.id
                ORDER BY e.id DESC
            """)
            return cursor.fetchall()

    # -------------------- DASHBOARD STATS --------------------
    def get_counts(self) -> Tuple[int, int, int, int]:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM learners")
            learner_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM teachers")
            teacher_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM subjects")
            subject_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM exams")
            exam_count = cursor.fetchone()[0]
            return learner_count, teacher_count, subject_count, exam_count

