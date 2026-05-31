"""
main.py
Entry point for the School Management System desktop application.
"""
import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt

from database import DatabaseManager
from ui.main_window import MainWindow


def main():
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    app.setApplicationName("School Management System")
    app.setApplicationVersion("1.0.0")

    db_manager = DatabaseManager()

    window = MainWindow(db_manager)
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

