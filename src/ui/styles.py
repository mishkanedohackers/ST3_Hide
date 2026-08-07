#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stylesheet and theme definitions"""

STYLES = {
    "purple": """
        QMainWindow {
            background-color: #0d0a1a;
        }
        QWidget {
            background-color: #0d0a1a;
            color: #e2d9f0;
        }
        QLabel {
            color: #e2d9f0;
        }
        QPushButton {
            background-color: #8b5cf6;
            color: #e2d9f0;
            border: 2px solid #8b5cf6;
            border-radius: 8px;
            padding: 8px 16px;
            font-weight: bold;
            font-size: 11px;
        }
        QPushButton:hover {
            background-color: #a78bfa;
            border-color: #a78bfa;
            box-shadow: 0 0 20px rgba(139, 92, 246, 0.5);
        }
        QPushButton:pressed {
            background-color: #6d28d9;
            border-color: #6d28d9;
        }
        QFrame {
            background-color: #1a1028;
            border: 1px solid rgba(139, 92, 246, 0.2);
            border-radius: 8px;
        }
        QScrollArea {
            background-color: #0d0a1a;
            border: none;
        }
        QProgressBar {
            background-color: #1a1028;
            border: 2px solid #8b5cf6;
            border-radius: 6px;
            text-align: center;
            color: #e2d9f0;
        }
        QProgressBar::chunk {
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 #8b5cf6, stop:1 #a78bfa);
        }
        QCheckBox {
            color: #e2d9f0;
        }
        QCheckBox::indicator {
            width: 18px;
            height: 18px;
        }
        QCheckBox::indicator:unchecked {
            background-color: #1a1028;
            border: 2px solid #8b5cf6;
            border-radius: 4px;
        }
        QCheckBox::indicator:checked {
            background-color: #8b5cf6;
            border: 2px solid #8b5cf6;
            border-radius: 4px;
        }
        QLineEdit {
            background-color: #1a1028;
            color: #e2d9f0;
            border: 2px solid rgba(139, 92, 246, 0.3);
            border-radius: 6px;
            padding: 6px;
        }
        QLineEdit:focus {
            border: 2px solid #8b5cf6;
            background-color: #2d1b3d;
        }
        QComboBox {
            background-color: #1a1028;
            color: #e2d9f0;
            border: 2px solid rgba(139, 92, 246, 0.3);
            border-radius: 6px;
            padding: 6px;
        }
        QComboBox::drop-down {
            background-color: #8b5cf6;
            border-radius: 4px;
        }
        QListWidget {
            background-color: #1a1028;
            color: #e2d9f0;
            border: 2px solid rgba(139, 92, 246, 0.3);
            border-radius: 6px;
        }
        QListWidget::item:selected {
            background-color: #8b5cf6;
        }
        QTabWidget::pane {
            border: 1px solid rgba(139, 92, 246, 0.2);
        }
        QTabBar::tab {
            background-color: #1a1028;
            color: #b8a8d0;
            padding: 8px 20px;
            border: 1px solid rgba(139, 92, 246, 0.2);
        }
        QTabBar::tab:selected {
            background-color: #8b5cf6;
            color: #e2d9f0;
            border-bottom: 2px solid #8b5cf6;
        }
        QHeaderView::section {
            background-color: #1a1028;
            color: #e2d9f0;
            padding: 6px;
            border: 1px solid rgba(139, 92, 246, 0.2);
        }
        QTableWidget {
            background-color: #0d0a1a;
            color: #e2d9f0;
            gridline-color: rgba(139, 92, 246, 0.1);
        }
        QTableWidget::item {
            padding: 6px;
        }
        QTableWidget::item:selected {
            background-color: #8b5cf6;
        }
    """,
    
    "dark": """
        QMainWindow {
            background-color: #1a1a1a;
        }
        QWidget {
            background-color: #1a1a1a;
            color: #e0e0e0;
        }
        QPushButton {
            background-color: #404040;
            color: #e0e0e0;
            border: 2px solid #505050;
            border-radius: 6px;
            padding: 6px 12px;
        }
        QPushButton:hover {
            background-color: #505050;
        }
        QFrame {
            background-color: #2a2a2a;
            border: 1px solid #404040;
        }
    """,
    
    "light": """
        QMainWindow {
            background-color: #f5f5f5;
        }
        QWidget {
            background-color: #f5f5f5;
            color: #222222;
        }
        QPushButton {
            background-color: #e0e0e0;
            color: #222222;
            border: 2px solid #d0d0d0;
            border-radius: 6px;
            padding: 6px 12px;
        }
        QPushButton:hover {
            background-color: #d0d0d0;
        }
        QFrame {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
        }
    """
}

def get_stylesheet(theme: str = "purple") -> str:
    """Get stylesheet for theme"""
    return STYLES.get(theme, STYLES["purple"])
