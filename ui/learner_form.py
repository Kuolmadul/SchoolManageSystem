"""
ui/learner_form.py
Form to register a new learner.
Features: first_name, surname, DOB (DD/MM/YYYY), grade.
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QDateEdit, QPushButton, QMessageBox, QGroupBox, QFormLayout
)
from PyQt5.QtCore import QDate

from models import Learner


class LearnerFormWidget(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("Register New Learner")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #1e293b;")
        layout.addWidget(title)

        desc = QLabel("Fill in the learner's details below and click Save.")
        desc.setStyleSheet("font-size: 14px; color: #64748b;")
        layout.addWidget(desc)

        layout.addSpacing(10)

        group = QGroupBox("Learner Information")
        form_layout = QFormLayout(group)
        form_layout.setSpacing(14)
        form_layout.setContentsMargins(20, 20, 20, 20)

        self.first_name_input = QLineEdit()
        self.first_name_input.setPlaceholderText("Enter first name")
        form_layout.addRow(self._label("First Name *"), self.first_name_input)

        self.surname_input = QLineEdit()
        self.surname_input.setPlaceholderText("Enter surname")
        form_layout.addRow(self._label("Surname *"), self.surname_input)

        self.dob_input = QDateEdit()
        self.dob_input.setCalendarPopup(True)
        self.dob_input.setDate(QDate.currentDate().addYears(-10))
        self.dob_input.setDisplayFormat("dd/MM/yyyy")
        form_layout.addRow(self._label("Date of Birth *"), self.dob_input)

        self.grade_input = QComboBox()
        self.grade_input.setEditable(True)
        self.grade_input.addItems([f"Grade {i}" for i in range(1, 13)])
        form_layout.addRow(self._label("Grade *"), self.grade_input)

        layout.addWidget(group)
        layout.addStretch()

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.clear_btn = QPushButton("Clear Form")
        self.clear_btn.setObjectName("secondaryButton")
        self.clear_btn.clicked.connect(self.clear_form)
        btn_layout.addWidget(self.clear_btn)

        self.save_btn = QPushButton("Save Learner")
        self.save_btn.setObjectName("primaryButton")
        self.save_btn.clicked.connect(self.save_learner)
        btn_layout.addWidget(self.save_btn)

        layout.addLayout(btn_layout)

    def _label(self, text: str) -> QLabel:
        lbl = QLabel(text)
        lbl.setObjectName("formLabel")
        return lbl

    def clear_form(self):
        self.first_name_input.clear()
        self.surname_input.clear()
        self.dob_input.setDate(QDate.currentDate().addYears(-10))
        self.grade_input.setCurrentIndex(0)

    def save_learner(self):
        first = self.first_name_input.text().strip()
        surname = self.surname_input.text().strip()
        grade = self.grade_input.currentText().strip()

        if not first or not surname or not grade:
            QMessageBox.warning(self, "Validation Error", "First Name, Surname, and Grade are required.")
            return

        learner = Learner(
            first_name=first,
            surname=surname,
            date_of_birth=self.dob_input.date().toString("dd/MM/yyyy"),
            grade=grade
        )

        try:
            self.db_manager.add_learner(
                learner.first_name, learner.surname, learner.date_of_birth, learner.grade
            )
            QMessageBox.information(self, "Success", "Learner registered successfully!")
            self.clear_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save learner:\n{str(e)}")

