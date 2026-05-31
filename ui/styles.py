"""
ui/styles.py
Application-wide stylesheet definitions.
"""

MAIN_STYLE = """
QMainWindow {
    background-color: #f1f5f9;
}

#sidebar {
    background-color: #0f172a;
    border-right: 1px solid #1e293b;
}

#navButton {
    background-color: transparent;
    color: #94a3b8;
    border: none;
    text-align: left;
    padding-left: 16px;
    font-size: 14px;
    font-weight: 500;
    border-radius: 6px;
    margin: 0px 8px;
}

#navButton:hover {
    background-color: #1e293b;
    color: #e2e8f0;
}

#navButton:checked {
    background-color: #334155;
    color: #f8fafc;
}

#header {
    background-color: #ffffff;
    border-bottom: 1px solid #e2e8f0;
}

#headerTitle {
    font-size: 20px;
    font-weight: bold;
    color: #1e293b;
}

#headerSubtitle {
    font-size: 14px;
    color: #64748b;
}

#contentArea {
    background-color: #f8fafc;
}

#card {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
}

#cardTitle {
    font-size: 14px;
    color: #64748b;
}

#cardValue {
    font-size: 32px;
    font-weight: bold;
}

QGroupBox {
    font-size: 16px;
    font-weight: bold;
    color: #1e293b;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    margin-top: 12px;
    padding-top: 16px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 8px;
}

#formLabel {
    font-size: 13px;
    font-weight: 600;
    color: #334155;
}

QLineEdit, QComboBox, QDateEdit, QDoubleSpinBox {
    padding: 10px 12px;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    font-size: 14px;
    background-color: #ffffff;
    color: #0f172a;
}

QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QDoubleSpinBox:focus {
    border: 2px solid #3b82f6;
}

QComboBox::drop-down {
    border: none;
    width: 30px;
}

QComboBox QAbstractItemView {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    selection-background-color: #e0f2fe;
    selection-color: #0f172a;
}

#primaryButton {
    background-color: #3b82f6;
    color: #ffffff;
    font-size: 14px;
    font-weight: 600;
    padding: 10px 24px;
    border: none;
    border-radius: 6px;
}

#primaryButton:hover {
    background-color: #2563eb;
}

#secondaryButton {
    background-color: #ffffff;
    color: #334155;
    font-size: 14px;
    font-weight: 600;
    padding: 10px 24px;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
}

#secondaryButton:hover {
    background-color: #f1f5f9;
}

QTabWidget::pane {
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    background-color: #ffffff;
}

QTabBar::tab {
    background-color: #f1f5f9;
    color: #64748b;
    padding: 10px 20px;
    font-size: 13px;
    font-weight: 600;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    margin-right: 4px;
}

QTabBar::tab:selected {
    background-color: #ffffff;
    color: #1e293b;
    border: 1px solid #e2e8f0;
    border-bottom: none;
}

QTabBar::tab:hover:!selected {
    background-color: #e2e8f0;
}

QTableWidget {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    gridline-color: #f1f5f9;
}

QHeaderView::section {
    background-color: #f8fafc;
    color: #334155;
    font-size: 12px;
    font-weight: 600;
    padding: 10px;
    border: none;
    border-bottom: 1px solid #e2e8f0;
}

QMessageBox {
    font-size: 14px;
}

QMessageBox QPushButton {
    padding: 8px 16px;
    font-size: 13px;
    font-weight: 600;
    border-radius: 4px;
}
"""

