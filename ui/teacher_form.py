"""
ui/teacher_form.py
Form to register a teacher linked to an existing subject.
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QPushButton, QMessageBox, QGroupBox, QFormLayout
)
from PyQt5.QtCore import Qt

from models import Teacher


class TeacherFormWidget(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self._build_ui()
        self.refresh_subjects()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("Register New Teacher")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #1e293b;")
        layout.addWidget(title)

        desc = QLabel("Select an existing subject and fill in teacher details.")
        desc.setStyleSheet("font-size: 14px; color: #64748b;")
        layout.addWidget(desc)

        layout.addSpacing(10)

        group = QGroupBox("Teacher Information")
        form_layout = QFormLayout(group)
        form_layout.setSpacing(14)
        form_layout.setContentsMargins(20, 20, 20, 20)

        self.subject_combo = QComboBox()
        form_layout.addRow(self._label("Subject *"), self.subject_combo)

        self.first_name_input = QLineEdit()
        self.first_name_input.setPlaceholderText("Enter first name")
        form_layout.addRow(self._label("First Name *"), self.first_name_input)

        self.last_name_input = QLineEdit()
        self.last_name_input.setPlaceholderText("Enter last name")
        form_layout.addRow(self._label("Last Name *"), self.last_name_input)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email address")
        form_layout.addRow(self._label("Email"), self.email_input)

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone number")
        form_layout.addRow(self._label("Phone"), self.phone_input)

        self.qualification_input = QLineEdit()
        self.qualification_input.setPlaceholderText("e.g., B.Ed, M.Sc")
        form_layout.addRow(self._label("Qualification"), self.qualification_input)

        layout.addWidget(group)
        layout.addStretch()

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.clear_btn = QPushButton("Clear Form")
        self.clear_btn.setObjectName("secondaryButton")
        self.clear_btn.clicked.connect(self.clear_form)
        btn_layout.addWidget(self.clear_btn)

        self.save_btn = QPushButton("Save Teacher")
        self.save_btn.setObjectName("primaryButton")
        self.save_btn.clicked.connect(self.save_teacher)
        btn_layout.addWidget(self.save_btn)

        layout.addLayout(btn_layout)

    def _label(self, text: str) -> QLabel:
        lbl = QLabel(text)
        lbl.setObjectName("formLabel")
        return lbl

    def refresh_subjects(self):
        self.subject_combo.clear()
        subjects = self.db_manager.get_all_subjects()
        if not subjects:
            self.subject_combo.addItem("No subjects available")
            self.subject_combo.setEnabled(False)
        else:
            self.subject_combo.setEnabled(True)
            for subj in subjects:
                display = f"{subj['subject_code']} - {subj['subject_title']}"
                self.subject_combo.addItem(display, subj["id"])

    def clear_form(self):
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.email_input.clear()
        self.phone_input.clear()
        self.qualification_input.clear()
        if self.subject_combo.count() > 0:
            self.subject_combo.setCurrentIndex(0)

    def save_teacher(self):
        first = self.first_name_input.text().strip()
        last = self.last_name_input.text().strip()

        if not first or not last:
            QMessageBox.warning(self, "Validation Error", "First Name and Last Name are required.")
            return

        subject_id = self.subject_combo.currentData()
        if subject_id is None:
            QMessageBox.warning(self, "Validation Error", "Please select a valid subject.")
            return

        try:
            self.db_manager.add_teacher(
                first, last,
                self.email_input.text().strip(),
                self.phone_input.text().strip(),
                self.qualification_input.text().strip(),
                subject_id
            )
            QMessageBox.information(self, "Success", "Teacher registered successfully!")
            self.clear_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save teacher:\n{str(e)}")

