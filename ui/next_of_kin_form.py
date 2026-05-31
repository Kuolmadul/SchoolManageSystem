"""
ui/next_of_kin_form.py
Form to register next of kin linked to an existing learner.
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QPushButton, QMessageBox, QGroupBox, QFormLayout
)
from PyQt5.QtCore import Qt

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

        self.learner_combo = QComboBox()
        form_layout.addRow(self._label("Learner *"), self.learner_combo)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Full name")
        form_layout.addRow(self._label("Full Name *"), self.name_input)

        self.relationship_input = QComboBox()
        self.relationship_input.setEditable(True)
        self.relationship_input.addItems(["Parent", "Guardian", "Sibling", "Aunt/Uncle", "Grandparent", "Other"])
        form_layout.addRow(self._label("Relationship *"), self.relationship_input)

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone number")
        form_layout.addRow(self._label("Phone"), self.phone_input)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email address")
        form_layout.addRow(self._label("Email"), self.email_input)

        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("Residential address")
        form_layout.addRow(self._label("Address"), self.address_input)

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
        self.relationship_input.setCurrentIndex(0)
        self.phone_input.clear()
        self.email_input.clear()
        self.address_input.clear()
        if self.learner_combo.count() > 0:
            self.learner_combo.setCurrentIndex(0)

    def save_nok(self):
        name = self.name_input.text().strip()
        relationship = self.relationship_input.currentText().strip()

        if not name or not relationship:
            QMessageBox.warning(self, "Validation Error", "Full Name and Relationship are required.")
            return

        learner_id = self.learner_combo.currentData()
        if learner_id is None:
            QMessageBox.warning(self, "Validation Error", "Please select a valid learner.")
            return

        try:
            self.db_manager.add_next_of_kin(
                name,
                self.phone_input.text().strip(),
                learner_id,
                relationship,
                self.email_input.text().strip(),
                self.address_input.text().strip()
            )
            QMessageBox.information(self, "Success", "Next of Kin registered successfully!")
            self.clear_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save next of kin:\n{str(e)}")

