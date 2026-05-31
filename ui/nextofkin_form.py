"""
ui/nextofkin_form.py
Form to register next of kin linked to an existing learner.
Features: name, phone, linked learner dropdown.
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QPushButton, QMessageBox, QGroupBox, QFormLayout
)

from models import NextOfKin


class NextOfKinFormWidget(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self._build_ui()
        self.refresh_learners()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("Register Next of Kin")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #1e293b;")
        layout.addWidget(title)

        desc = QLabel("Link a next of kin to an existing learner.")
        desc.setStyleSheet("font-size: 14px; color: #64748b;")
        layout.addWidget(desc)

        layout.addSpacing(10)

        group = QGroupBox("Next of Kin Information")
        form_layout = QFormLayout(group)
        form_layout.setSpacing(14)
        form_layout.setContentsMargins(20, 20, 20, 20)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Full name")
        form_layout.addRow(self._label("Name *"), self.name_input)

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone number")
        form_layout.addRow(self._label("Phone"), self.phone_input)

        self.learner_combo = QComboBox()
        form_layout.addRow(self._label("Linked Learner *"), self.learner_combo)

        layout.addWidget(group)
        layout.addStretch()

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.clear_btn = QPushButton("Clear Form")
        self.clear_btn.setObjectName("secondaryButton")
        self.clear_btn.clicked.connect(self.clear_form)
        btn_layout.addWidget(self.clear_btn)

        self.save_btn = QPushButton("Save Next of Kin")
        self.save_btn.setObjectName("primaryButton")
        self.save_btn.clicked.connect(self.save_nok)
        btn_layout.addWidget(self.save_btn)

        layout.addLayout(btn_layout)

    def _label(self, text: str) -> QLabel:
        lbl = QLabel(text)
        lbl.setObjectName("formLabel")
        return lbl

    def refresh_learners(self):
        self.learner_combo.clear()
        learners = self.db_manager.get_all_learners()
        if not learners:
            self.learner_combo.addItem("No learners available")
            self.learner_combo.setEnabled(False)
        else:
            self.learner_combo.setEnabled(True)
            for learner in learners:
                display = f"{learner['first_name']} {learner['surname']} (Grade {learner['grade']})"
                self.learner_combo.addItem(display, learner["id"])

    def clear_form(self):
        self.name_input.clear()
        self.phone_input.clear()
        if self.learner_combo.count() > 0:
            self.learner_combo.setCurrentIndex(0)

    def save_nok(self):
        name = self.name_input.text().strip()

        if not name:
            QMessageBox.warning(self, "Validation Error", "Name is required.")
            return

        learner_id = self.learner_combo.currentData()
        if learner_id is None:
            QMessageBox.warning(self, "Validation Error", "Please select a valid learner.")
            return

        try:
            self.db_manager.add_next_of_kin(
                name, self.phone_input.text().strip(), learner_id
            )
            QMessageBox.information(self, "Success", "Next of Kin registered successfully!")
            self.clear_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save next of kin:\n{str(e)}")

