"""
ui/dashboard.py
Dashboard page with summary statistic cards.
"""
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QFrame, QGridLayout, QSizePolicy
)
from PyQt5.QtCore import Qt


class DashboardWidget(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.setObjectName("contentArea")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(24)

        welcome = QLabel("Overview")
        welcome.setStyleSheet("font-size: 24px; font-weight: bold; color: #1e293b;")
        layout.addWidget(welcome)

        desc = QLabel("Quick snapshot of the school's current records.")
        desc.setStyleSheet("font-size: 14px; color: #64748b;")
        layout.addWidget(desc)

        layout.addSpacing(10)

        grid = QGridLayout()
        grid.setSpacing(20)

        self.card_learners = self._create_card("Learners", "0", "#0ea5e9")
        self.card_teachers = self._create_card("Teachers", "0", "#8b5cf6")
        self.card_subjects = self._create_card("Subjects", "0", "#f59e0b")
        self.card_exams = self._create_card("Exams", "0", "#10b981")

        grid.addWidget(self.card_learners, 0, 0)
        grid.addWidget(self.card_teachers, 0, 1)
        grid.addWidget(self.card_subjects, 0, 2)
        grid.addWidget(self.card_exams, 0, 3)

        layout.addLayout(grid)
        layout.addStretch()

        self.refresh()

    def _create_card(self, title: str, value: str, color: str) -> QFrame:
        card = QFrame()
        card.setObjectName("card")
        card.setMinimumHeight(140)
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)

        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")
        layout.addWidget(title_label)

        value_label = QLabel(value)
        value_label.setObjectName("cardValue")
        value_label.setStyleSheet(f"color: {color};")
        layout.addWidget(value_label)

        card.value_label = value_label
        return card

    def refresh(self):
        counts = self.db_manager.get_counts()
        self.card_learners.value_label.setText(str(counts[0]))
        self.card_teachers.value_label.setText(str(counts[1]))
        self.card_subjects.value_label.setText(str(counts[2]))
        self.card_exams.value_label.setText(str(counts[3]))

