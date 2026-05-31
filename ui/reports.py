"""
ui/reports.py
Reports page with tabbed tables for Learners, Teachers, Subjects, and Exams.
"""
from datetime import datetime

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem,
    QTabWidget, QHeaderView, QAbstractItemView
)
from PyQt5.QtCore import Qt


class ReportsWidget(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("Reports")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #1e293b;")
        layout.addWidget(title)

        desc = QLabel("View all registered records in the system.")
        desc.setStyleSheet("font-size: 14px; color: #64748b;")
        layout.addWidget(desc)

        layout.addSpacing(10)

        self.tabs = QTabWidget()

        # Learners Tab
        self.learners_table = self._create_table()
        self.tabs.addTab(self.learners_table, "Learners")

        # Teachers Tab
        self.teachers_table = self._create_table()
        self.tabs.addTab(self.teachers_table, "Teachers")

        # Subjects Tab
        self.subjects_table = self._create_table()
        self.tabs.addTab(self.subjects_table, "Subjects")

        # Exams Tab
        self.exams_table = self._create_table()
        self.tabs.addTab(self.exams_table, "Exams")

        layout.addWidget(self.tabs)

    def _create_table(self) -> QTableWidget:
        table = QTableWidget()
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setAlternatingRowColors(True)
        table.horizontalHeader().setStretchLastSection(True)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.verticalHeader().setVisible(False)
        table.setStyleSheet("""
            QTableWidget {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
            }
            QTableWidget::item:selected {
                background-color: #e0f2fe;
                color: #0f172a;
            }
        """)
        return table

    def refresh_all(self):
        self._load_learners()
        self._load_teachers()
        self._load_subjects()
        self._load_exams()

    def _format_dob(self, dob_str: str) -> str:
        """Format date of birth to DD/MM/YYYY."""
        if not dob_str:
            return ""
        for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%m/%d/%Y", "%d-%m-%Y"):
            try:
                dt = datetime.strptime(dob_str, fmt)
                return dt.strftime("%d/%m/%Y")
            except ValueError:
                continue
        return dob_str

    def _load_learners(self):
        data = self.db_manager.get_all_learners()
        headers = ["ID", "First Name", "Surname", "Date of Birth", "Grade"]
        keys = ["id", "first_name", "surname", "date_of_birth", "grade"]
        self._populate_table(self.learners_table, headers, data, keys, dob_key="date_of_birth")

    def _load_teachers(self):
        data = self.db_manager.get_all_teachers()
        headers = ["ID", "First Name", "Last Name", "Email", "Phone", "Qualification", "Subject"]
        keys = ["id", "first_name", "last_name", "email", "phone", "qualification", "subject_title"]
        self._populate_table(self.teachers_table, headers, data, keys)

    def _load_subjects(self):
        data = self.db_manager.get_all_subjects()
        headers = ["ID", "Subject Code", "Subject Title"]
        keys = ["id", "subject_code", "subject_title"]
        self._populate_table(self.subjects_table, headers, data, keys)

    def _load_exams(self):
        data = self.db_manager.get_all_exams()
        headers = ["ID", "Learner", "Subject", "Exam Date", "Score", "Max Score", "Remarks"]
        keys = ["id", "learner_name", "subject_title", "exam_date", "score", "max_score", "remarks"]
        self._populate_table(self.exams_table, headers, data, keys)

    def _populate_table(self, table: QTableWidget, headers: list, rows: list, keys: list, dob_key: str = None):
        table.clear()
        table.setColumnCount(len(headers))
        table.setHorizontalHeaderLabels(headers)
        table.setRowCount(len(rows))

        for r_idx, row in enumerate(rows):
            for c_idx, key in enumerate(keys):
                value = row[key] if key in row.keys() else ""
                if dob_key and key == dob_key:
                    value = self._format_dob(str(value))
                item = QTableWidgetItem(str(value) if value is not None else "")
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                table.setItem(r_idx, c_idx, item)

        table.resizeColumnsToContents()

