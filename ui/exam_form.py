"""
ui/exam_form.py
Form to register an exam linked to a learner and a subject.
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QDateEdit, QDoubleSpinBox, QPushButton,
    QMessageBox, QGroupBox, QFormLayout
)
from PyQt5.QtCore import Qt, QDate

from models import Exam


class ExamFormWidget(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self._build_ui()
        self.refresh_dropdowns()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("Register Exam Result")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #1e293b;")
        layout.addWidget(title)

        desc = QLabel("Record an exam score for a learner in a specific subject.")
        desc.setStyleSheet("font-size: 14px; color: #64748b;")
        layout.addWidget(desc)

        layout.addSpacing(10)

        group = QGroupBox("Exam Information")
        form_layout = QFormLayout(group)
        form_layout.setSpacing(14)
        form_layout.setContentsMargins(20, 20, 20, 20)

        self.learner_combo = QComboBox()
        form_layout.addRow(self._label("Learner *"), self.learner_combo)

        self.subject_combo = QComboBox()
        form_layout.addRow(self._label("Subject *"), self.subject_combo)

        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setDisplayFormat("yyyy-MM-dd")
        form_layout.addRow(self._label("Exam Date *"), self.date_input)

        self.score_input = QDoubleSpinBox()
        self.score_input.setRange(0, 9999)
        self.score_input.setDecimals(2)
        self.score_input.setValue(0)
        form_layout.addRow(self._label("Score *"), self.score_input)

        self.max_score_input = QDoubleSpinBox()
        self.max_score_input.setRange(1, 9999)
        self.max_score_input.setDecimals(2)
        self.max_score_input.setValue(100)
        form_layout.addRow(self._label("Max Score"), self.max_score_input)

        self.remarks_input = QLineEdit()
        self.remarks_input.setPlaceholderText("Optional remarks")
        form_layout.addRow(self._label("Remarks"), self.remarks_input)

        layout.addWidget(group)
        layout.addStretch()

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        self.clear_btn = QPushButton("Clear Form")
        self.clear_btn.setObjectName("secondaryButton")
        self.clear_btn.clicked.connect(self.clear_form)
        btn_layout.addWidget(self.clear_btn)

        self.save_btn = QPushButton("Save Exam")
        self.save_btn.setObjectName("primaryButton")
        self.save_btn.clicked.connect(self.save_exam)
        btn_layout.addWidget(self.save_btn)

        layout.addLayout(btn_layout)

    def _label(self, text: str) -> QLabel:
        lbl = QLabel(text)
        lbl.setObjectName("formLabel")
        return lbl

    def refresh_dropdowns(self):
        # Refresh learners
        self.learner_combo.clear()
        learners = self.db_manager.get_all_learners()
        if not learners:
            self.learner_combo.addItem("No learners available")
            self.learner_combo.setEnabled(False)
        else:
            self.learner_combo.setEnabled(True)
            for learner in learners:
                display = f"{learner['first_name']} {learner['surname']}"
                self.learner_combo.addItem(display, learner["id"])

        # Refresh subjects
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
        self.score_input.setValue(0)
        self.max_score_input.setValue(100)
        self.remarks_input.clear()
        self.date_input.setDate(QDate.currentDate())
        if self.learner_combo.count() > 0:
            self.learner_combo.setCurrentIndex(0)
        if self.subject_combo.count() > 0:
            self.subject_combo.setCurrentIndex(0)

    def save_exam(self):
        learner_id = self.learner_combo.currentData()
        subject_id = self.subject_combo.currentData()

        if learner_id is None or subject_id is None:
            QMessageBox.warning(self, "Validation Error", "Please select a valid learner and subject.")
            return

        score = self.score_input.value()
        max_score = self.max_score_input.value()

        if score < 0 or max_score <= 0:
            QMessageBox.warning(self, "Validation Error", "Score and Max Score must be valid numbers.")
            return

        try:
            self.db_manager.add_exam(
                learner_id, subject_id,
                self.date_input.date().toString("yyyy-MM-dd"),
                score, max_score,
                self.remarks_input.text().strip()
            )
            QMessageBox.information(self, "Success", "Exam recorded successfully!")
            self.clear_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save exam:\n{str(e)}")

