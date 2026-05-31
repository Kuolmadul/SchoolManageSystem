"""
ui/main_window.py
Main application window with sidebar navigation and stacked content.
"""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QStackedWidget, QFrame
)
from PyQt5.QtCore import Qt

from ui.styles import MAIN_STYLE
from ui.dashboard import DashboardWidget
from ui.learner_form import LearnerFormWidget
from ui.teacher_form import TeacherFormWidget
from ui.subject_form import SubjectFormWidget
from ui.nextofkin_form import NextOfKinFormWidget
from ui.exam_form import ExamFormWidget
from ui.reports import ReportsWidget


class MainWindow(QMainWindow):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.nav_buttons = []
        self.setWindowTitle("School Management System")
        self.setMinimumSize(1200, 800)
        self.setStyleSheet(MAIN_STYLE)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        sidebar = self._build_sidebar()
        main_layout.addWidget(sidebar, 0)

        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)

        header = self._build_header()
        right_layout.addWidget(header, 0)

        self.stacked_widget = QStackedWidget()
        self.stacked_widget.setObjectName("contentArea")

        self.dashboard_page = DashboardWidget(self.db_manager)
        self.learner_page = LearnerFormWidget(self.db_manager)
        self.teacher_page = TeacherFormWidget(self.db_manager)
        self.subject_page = SubjectFormWidget(self.db_manager)
        self.nok_page = NextOfKinFormWidget(self.db_manager)
        self.exam_page = ExamFormWidget(self.db_manager)
        self.reports_page = ReportsWidget(self.db_manager)

        self.stacked_widget.addWidget(self.dashboard_page)      # 0
        self.stacked_widget.addWidget(self.learner_page)        # 1
        self.stacked_widget.addWidget(self.teacher_page)        # 2
        self.stacked_widget.addWidget(self.subject_page)        # 3
        self.stacked_widget.addWidget(self.nok_page)            # 4
        self.stacked_widget.addWidget(self.exam_page)           # 5
        self.stacked_widget.addWidget(self.reports_page)        # 6

        right_layout.addWidget(self.stacked_widget, 1)
        main_layout.addWidget(right_widget, 1)

        self.set_active_nav(0)

    def _build_sidebar(self) -> QFrame:
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(240)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 20, 0, 20)
        layout.setSpacing(4)
        layout.setAlignment(Qt.AlignTop)

        logo = QLabel("  SCHOOL MS")
        logo.setStyleSheet("color: #f8fafc; font-size: 18px; font-weight: bold; padding: 10px 16px;")
        layout.addWidget(logo)

        layout.addSpacing(20)

        nav_items = [
            ("Dashboard", 0),
            ("Register Learner", 1),
            ("Register Teacher", 2),
            ("Register Subject", 3),
            ("Register Next of Kin", 4),
            ("Register Exam", 5),
            ("Reports", 6),
        ]

        for text, index in nav_items:
            btn = QPushButton(f"  {text}")
            btn.setObjectName("navButton")
            btn.setCheckable(True)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setFixedHeight(48)
            btn.clicked.connect(lambda checked, idx=index: self._on_nav_clicked(idx))
            layout.addWidget(btn)
            self.nav_buttons.append(btn)

        layout.addStretch()

        footer = QLabel("  v1.0.0")
        footer.setStyleSheet("color: #64748b; font-size: 11px; padding: 10px;")
        layout.addWidget(footer)

        return sidebar

    def _build_header(self) -> QFrame:
        header = QFrame()
        header.setObjectName("header")
        header.setFixedHeight(70)
        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)

        self.header_title = QLabel("Dashboard")
        self.header_title.setObjectName("headerTitle")
        layout.addWidget(self.header_title)

        layout.addStretch()

        self.header_subtitle = QLabel("Welcome back, Admin")
        self.header_subtitle.setObjectName("headerSubtitle")
        layout.addWidget(self.header_subtitle)

        return header

    def _on_nav_clicked(self, index: int):
        self.set_active_nav(index)

    def set_active_nav(self, index: int):
        for i, btn in enumerate(self.nav_buttons):
            btn.setChecked(i == index)

        self.stacked_widget.setCurrentIndex(index)

        titles = [
            "Dashboard",
            "Register Learner",
            "Register Teacher",
            "Register Subject",
            "Register Next of Kin",
            "Register Exam",
            "Reports",
        ]
        self.header_title.setText(titles[index])

        if index == 0:
            self.dashboard_page.refresh()
        elif index == 2:
            self.teacher_page.refresh_subjects()
        elif index == 4:
            self.nok_page.refresh_learners()
        elif index == 5:
            self.exam_page.refresh_dropdowns()
        elif index == 6:
            self.reports_page.refresh_all()

