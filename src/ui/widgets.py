#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Custom widgets for ST3_Hide UI"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar,
    QPushButton, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QIcon

class CustomProgressBar(QWidget):
    """Custom progress bar with label and percentage"""
    
    def __init__(self, title: str = "", parent=None):
        super().__init__(parent)
        self.init_ui(title)
    
    def init_ui(self, title: str):
        """Initialize UI"""
        layout = QVBoxLayout()
        
        if title:
            title_label = QLabel(title)
            title_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
            layout.addWidget(title_label)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setTextVisible(True)
        layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("Waiting...")
        self.status_label.setStyleSheet("color: #b8a8d0;")
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
    
    def set_value(self, value: int):
        """Set progress value"""
        self.progress_bar.setValue(value)
    
    def set_status(self, status: str):
        """Set status text"""
        self.status_label.setText(status)
    
    def reset(self):
        """Reset progress bar"""
        self.progress_bar.setValue(0)
        self.status_label.setText("Ready")

class StatisticsCard(QFrame):
    """Card widget for displaying statistics"""
    
    def __init__(self, title: str, value: str = "0", unit: str = "", parent=None):
        super().__init__(parent)
        self.init_ui(title, value, unit)
    
    def init_ui(self, title: str, value: str, unit: str):
        """Initialize UI"""
        layout = QVBoxLayout()
        layout.setSpacing(8)
        
        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 9))
        title_label.setStyleSheet("color: #b8a8d0;")
        layout.addWidget(title_label)
        
        # Value
        value_label = QLabel(f"{value} {unit}")
        value_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        value_label.setStyleSheet("color: #a78bfa;")
        self.value_label = value_label
        layout.addWidget(value_label)
        
        self.setLayout(layout)
        self.setStyleSheet("""
            QFrame {
                background-color: #1a1028;
                border: 2px solid rgba(139, 92, 246, 0.3);
                border-radius: 8px;
                padding: 12px;
            }
        """)
    
    def set_value(self, value: str, unit: str = ""):
        """Set card value"""
        self.value_label.setText(f"{value} {unit}")

class ActionButton(QPushButton):
    """Custom action button with enhanced styling"""
    
    clicked_with_data = pyqtSignal(object)
    
    def __init__(self, text: str = "", icon=None, parent=None):
        super().__init__(text, parent)
        self.data = None
        if icon:
            self.setIcon(icon)
        self.setMinimumHeight(36)
    
    def set_data(self, data: object):
        """Set associated data"""
        self.data = data

class SectionFrame(QFrame):
    """Frame for grouping related widgets"""
    
    def __init__(self, title: str = "", parent=None):
        super().__init__(parent)
        self.init_ui(title)
    
    def init_ui(self, title: str):
        """Initialize UI"""
        self.main_layout = QVBoxLayout()
        
        if title:
            title_label = QLabel(title)
            title_label.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            title_label.setStyleSheet("color: #a78bfa;")
            self.main_layout.addWidget(title_label)
            self.main_layout.addSpacing(8)
        
        self.setLayout(self.main_layout)
    
    def add_widget(self, widget: QWidget):
        """Add widget to section"""
        self.main_layout.addWidget(widget)
    
    def add_layout(self, layout):
        """Add layout to section"""
        self.main_layout.addLayout(layout)
