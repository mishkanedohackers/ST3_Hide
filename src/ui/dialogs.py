#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dialog windows for ST3_Hide"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFileDialog, QMessageBox, QComboBox, QSpinBox, QCheckBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class FileSelectDialog(QDialog):
    """Dialog for selecting file or folder"""
    
    def __init__(self, mode: str = "file", parent=None):
        super().__init__(parent)
        self.file_path = None
        self.mode = mode
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle("Select " + ("File" if self.mode == "file" else "Folder"))
        self.setGeometry(100, 100, 400, 150)
        
        layout = QVBoxLayout()
        
        label = QLabel(f"Select a {self.mode} to process:")
        label.setFont(QFont("Arial", 10))
        layout.addWidget(label)
        
        self.path_label = QLabel("No file selected")
        self.path_label.setStyleSheet("color: #b8a8d0; word-wrap: break-word;")
        layout.addWidget(self.path_label)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        browse_btn = QPushButton("Browse")
        browse_btn.clicked.connect(self.browse)
        button_layout.addWidget(browse_btn)
        
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def browse(self):
        """Browse for file/folder"""
        if self.mode == "file":
            file_path, _ = QFileDialog.getOpenFileName(self, "Select File")
            if file_path:
                self.file_path = file_path
                self.path_label.setText(file_path)
        else:
            folder_path = QFileDialog.getExistingDirectory(self, "Select Folder")
            if folder_path:
                self.file_path = folder_path
                self.path_label.setText(folder_path)
    
    def get_path(self):
        """Get selected file path"""
        return self.file_path

class EraseMethodDialog(QDialog):
    """Dialog for selecting erasure method"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.method = "zeros"
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle("Select Erasure Method")
        self.setGeometry(100, 100, 400, 250)
        
        layout = QVBoxLayout()
        
        label = QLabel("Choose erasure method:")
        label.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        layout.addWidget(label)
        
        # Method selection
        self.method_combo = QComboBox()
        self.method_combo.addItem("Overwrite with Zeros (Fast)", "zeros")
        self.method_combo.addItem("Gutmann Method (35 passes, Secure)", "gutmann")
        self.method_combo.addItem("Random Data + Rename (Balanced)", "random")
        self.method_combo.currentIndexChanged.connect(self.on_method_changed)
        layout.addWidget(self.method_combo)
        
        # Description
        self.desc_label = QLabel()
        self.desc_label.setStyleSheet("color: #b8a8d0; margin-top: 10px;")
        self.desc_label.setWordWrap(True)
        layout.addWidget(self.desc_label)
        self.on_method_changed(0)
        
        # Buttons
        button_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addStretch()
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def on_method_changed(self, index):
        """Update description when method changes"""
        descriptions = {
            "zeros": "Fast method. Overwrites file with zeros. Suitable for everyday use.",
            "gutmann": "Most secure. Uses Gutmann method with 35 passes. Slower but more secure.",
            "random": "Balanced approach. Overwrites with random data and renames file."
        }
        
        method = self.method_combo.itemData(index)
        self.method = method
        self.desc_label.setText(descriptions.get(method, ""))
    
    def get_method(self):
        """Get selected erasure method"""
        return self.method

class HideMethodDialog(QDialog):
    """Dialog for selecting file hiding method"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.method = "attributes"
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle("Select Hiding Method")
        self.setGeometry(100, 100, 400, 300)
        
        layout = QVBoxLayout()
        
        label = QLabel("Choose file hiding method:")
        label.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        layout.addWidget(label)
        
        # Method selection
        self.method_combo = QComboBox()
        self.method_combo.addItem("Standard Attributes (+h +s)", "attributes")
        self.method_combo.addItem("Deep Hiding (Rename + Move)", "deep")
        self.method_combo.addItem("Cryptographic (XOR Encryption)", "crypto")
        self.method_combo.currentIndexChanged.connect(self.on_method_changed)
        layout.addWidget(self.method_combo)
        
        # Description
        self.desc_label = QLabel()
        self.desc_label.setStyleSheet("color: #b8a8d0; margin-top: 10px;")
        self.desc_label.setWordWrap(True)
        layout.addWidget(self.desc_label)
        
        # Delete original checkbox
        self.delete_original_check = QCheckBox("Delete original file after hiding")
        layout.addWidget(self.delete_original_check)
        
        self.on_method_changed(0)
        
        # Buttons
        button_layout = QHBoxLayout()
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addStretch()
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def on_method_changed(self, index):
        """Update description when method changes"""
        descriptions = {
            "attributes": "Standard Windows file hiding. File is hidden from normal view.",
            "deep": "Advanced hiding. File is moved to hidden directory and renamed.",
            "crypto": "Most secure. File is encrypted with XOR and stored in hidden location."
        }
        
        method = self.method_combo.itemData(index)
        self.method = method
        self.desc_label.setText(descriptions.get(method, ""))
    
    def get_method(self):
        """Get selected hiding method"""
        return self.method
    
    def delete_original(self):
        """Check if original should be deleted"""
        return self.delete_original_check.isChecked()
