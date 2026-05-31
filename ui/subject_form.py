"""
ui/subject_form.py
Form to register a new subject.
Features: subject_code, subject_title.
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox, QGroupBox, QFormLayout
)

from models import Subject


class SubjectFormWidget(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("Register New Subject")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #1e293b;")
        layout.addWidget(title)

        desc = QLabel("Enter subject details below.")
        desc.setStyleSheet("font-size: 14px; color: #64748b;")
        layout.addWidget(desc)

        layout.addSpacing(10)

        group = QGroupBox("Subject Information")
        form_layout = QFormLayout(group)
        form_layout.setSpacing(14)
        form_layout.setContentsMargins(20, 20, 20, 20)

        self.code_input = QLineEdit()
        self.code_input.setPlaceholderText("e.g., MAT101")
        form_layout.addRow(self._label("Subject Code *"), self.code_input)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("e.g., Mathematics")
        form_layout.addRow(self._label("Subject Title *"), self.title_input)

        layout.addWidget(group)
        layout.addStretch()

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.clear_btn = QPushButton("Clear Form")
        self.clear_btn.setObjectName("secondaryButton")
        self.clear_btn.clicked.connect(self.clear_form)
        btn_layout.addWidget(self.clear_btn)

        self.save_btn = QPushButton("Save Subject")
        self.save_btn.setObjectName("primaryButton")
        self.save_btn.clicked.connect(self.save_subject)
        btn_layout.addWidget(self.save_btn)

        layout.addLayout(btn_layout)

    def _label(self, text: str) -> QLabel:
        lbl = QLabel(text)
        lbl.setObjectName("formLabel")
        return lbl

    def clear_form(self):
        self.code_input.clear()
        self.title_input.clear()

    def save_subject(self):
        code = self.code_input.text().strip()
        title = self.title_input.text().strip()

        if not code or not title:
            QMessageBox.warning(self, "Validation Error", "Subject Code and Title are required.")
            return

        try:
            self.db_manager.add_subject(code, title)
            QMessageBox.information(self, "Success", "Subject registered successfully!")
            self.clear_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save subject:\n{str(e)}")

