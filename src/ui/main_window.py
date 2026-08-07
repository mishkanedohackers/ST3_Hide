#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Main window for ST3_Hide"""

import sys
import threading
from pathlib import Path
from typing import Dict, Any

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QLabel,
    QPushButton, QFrame, QStackedWidget, QScrollArea, QCheckBox,
    QListWidget, QListWidgetItem, QLineEdit, QMessageBox, QProgressBar
)
from PyQt6.QtCore import Qt, pyqtSignal, QObject, QThread
from PyQt6.QtGui import QFont, QIcon, QColor

from utils.logger import get_logger
from config.settings import load_config, save_config
from config.language import get_text
from ui.styles import get_stylesheet
from ui.widgets import StatisticsCard, CustomProgressBar, SectionFrame
from ui.dialogs import FileSelectDialog, EraseMethodDialog, HideMethodDialog

from core.file_operations import FileOperations
from core.registry_cleaner import RegistryCleaner
from core.temp_cleaner import TempCleaner
from core.browser_cleaner import BrowserCleaner
from core.logs_cleaner import LogsCleaner
from core.file_eraser import FileEraser

logger = get_logger()

class WorkerThread(QThread):
    """Worker thread for background operations"""
    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    finished = pyqtSignal(bool, str)
    
    def __init__(self, operation_type: str, params: Dict):
        super().__init__()
        self.operation_type = operation_type
        self.params = params
    
    def run(self):
        """Execute operation in thread"""
        try:
            if self.operation_type == "hide_file":
                self.hide_file()
            elif self.operation_type == "system_clean":
                self.system_clean()
            elif self.operation_type == "erase_file":
                self.erase_file()
        except Exception as e:
            logger.error(f"Worker thread error: {e}")
            self.finished.emit(False, str(e))
    
    def hide_file(self):
        """Hide file operation"""
        try:
            file_path = self.params.get("file_path")
            method = self.params.get("method", "attributes")
            
            self.status.emit("Hiding file...")
            
            if method == "attributes":
                success, msg = FileOperations.hide_file_attributes(file_path)
            elif method == "deep":
                success, msg = FileOperations.hide_file_deep(file_path)
            elif method == "crypto":
                success, msg = FileOperations.hide_file_crypto(file_path)
            else:
                success, msg = False, "Unknown method"
            
            self.finished.emit(success, msg)
        except Exception as e:
            self.finished.emit(False, str(e))
    
    def system_clean(self):
        """System cleaning operation"""
        try:
            total_files = 0
            total_size = 0
            
            operations = self.params.get("operations", [])
            
            if "registry" in operations:
                self.status.emit("Cleaning registry...")
                success, count = RegistryCleaner.clean_recent_docs()
                total_files += count
                success, count = RegistryCleaner.clean_run_mru()
                total_files += count
                success, count = RegistryCleaner.clean_user_assist()
                total_files += count
            
            if "temp" in operations:
                self.status.emit("Cleaning temporary files...")
                success, files, size = TempCleaner.clean_windows_temp()
                total_files += files
                total_size += size
                success, files, size = TempCleaner.clean_prefetch()
                total_files += files
                total_size += size
            
            if "browser" in operations:
                self.status.emit("Cleaning browsers...")
                success, results = BrowserCleaner.clean_all_browsers()
                for browser, (files, size) in results.items():
                    total_files += files
                    total_size += size
            
            if "logs" in operations:
                self.status.emit("Cleaning logs...")
                success, count = LogsCleaner.clear_event_logs()
                total_files += count
                success, count = LogsCleaner.clean_antivirus_logs()
                total_files += count
            
            self.progress.emit(100)
            self.finished.emit(True, f"Cleaned {total_files} items")
        except Exception as e:
            self.finished.emit(False, str(e))
    
    def erase_file(self):
        """File erasure operation"""
        try:
            file_path = self.params.get("file_path")
            method = self.params.get("method", "zeros")
            
            self.status.emit(f"Erasing file with {method} method...")
            success, msg = FileEraser.erase_gutmann(file_path, self.progress.emit) if method == "gutmann" else FileEraser.erase_with_zeros(file_path)
            
            self.finished.emit(success, msg)
        except Exception as e:
            self.finished.emit(False, str(e))

class ST3HideMainWindow(QMainWindow):
    """Main window for ST3_Hide application"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__()
        self.config = config
        self.language = config.get("language", "en")
        self.theme = config.get("theme", "purple")
        self.stats = {
            "files_hidden": 0,
            "files_erased": 0,
            "items_cleaned": 0,
        }
        self.worker_thread = None
        
        self.init_ui()
        self.apply_styles()
    
    def init_ui(self):
        """Initialize main UI"""
        self.setWindowTitle("ST3_Hide - Digital Footprint Cleaner")
        self.setGeometry(100, 100, 1000, 700)
        self.setMinimumSize(1000, 700)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left sidebar navigation
        self.sidebar = self.create_sidebar()
        main_layout.addWidget(self.sidebar, 1)
        
        # Right content area
        self.content_stack = QStackedWidget()
        
        # Create pages
        self.dashboard_page = self.create_dashboard_page()
        self.hide_files_page = self.create_hide_files_page()
        self.system_cleaner_page = self.create_system_cleaner_page()
        self.eraser_page = self.create_eraser_page()
        self.settings_page = self.create_settings_page()
        self.about_page = self.create_about_page()
        
        self.content_stack.addWidget(self.dashboard_page)
        self.content_stack.addWidget(self.hide_files_page)
        self.content_stack.addWidget(self.system_cleaner_page)
        self.content_stack.addWidget(self.eraser_page)
        self.content_stack.addWidget(self.settings_page)
        self.content_stack.addWidget(self.about_page)
        
        main_layout.addWidget(self.content_stack, 4)
    
    def create_sidebar(self) -> QFrame:
        """Create left sidebar navigation"""
        sidebar = QFrame()
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #1a1028;
                border-right: 2px solid rgba(139, 92, 246, 0.2);
            }
        """)
        
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 20, 0, 20)
        layout.setSpacing(10)
        
        # Logo/Title
        title = QLabel("ST3_Hide")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #a78bfa; text-align: center; padding: 10px;")
        layout.addWidget(title)
        
        version = QLabel("v2.0.0")
        version.setFont(QFont("Arial", 8))
        version.setStyleSheet("color: #b8a8d0; text-align: center;")
        layout.addWidget(version)
        
        layout.addSpacing(20)
        
        # Navigation buttons
        nav_items = [
            ("Dashboard", 0),
            ("Hide Files", 1),
            ("System Cleaner", 2),
            ("Eraser", 3),
            ("Settings", 4),
            ("About", 5),
        ]
        
        for text, page_index in nav_items:
            btn = QPushButton(text)
            btn.setMinimumHeight(40)
            btn.clicked.connect(lambda checked, idx=page_index: self.content_stack.setCurrentIndex(idx))
            layout.addWidget(btn)
        
        layout.addStretch()
        
        # Exit button
        exit_btn = QPushButton("Exit")
        exit_btn.setMinimumHeight(40)
        exit_btn.setStyleSheet("""
            QPushButton {
                background-color: #6d28d9;
            }
            QPushButton:hover {
                background-color: #8b5cf6;
            }
        """)
        exit_btn.clicked.connect(self.close)
        layout.addWidget(exit_btn)
        
        return sidebar
    
    def create_dashboard_page(self) -> QWidget:
        """Create dashboard page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Title
        title = QLabel("ST3_Hide Dashboard")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #a78bfa;")
        layout.addWidget(title)
        
        # Description
        desc = QLabel(
            "ST3_Hide — профессиональный инструмент для очистки и скрытия цифровых следов.\n"
            "Разработано командой ST3 для максимальной приватности и безопасности."
        )
        desc.setStyleSheet("color: #b8a8d0; line-height: 1.5;")
        layout.addWidget(desc)
        
        # Statistics
        stats_layout = QHBoxLayout()
        self.stat_hidden = StatisticsCard("Files Hidden", "0", "")
        self.stat_erased = StatisticsCard("Files Erased", "0", "")
        self.stat_cleaned = StatisticsCard("Items Cleaned", "0", "")
        
        stats_layout.addWidget(self.stat_hidden)
        stats_layout.addWidget(self.stat_erased)
        stats_layout.addWidget(self.stat_cleaned)
        
        layout.addLayout(stats_layout)
        
        # Action buttons
        btn_layout = QHBoxLayout()
        
        quick_start_btn = QPushButton("Quick Clean")
        quick_start_btn.setMinimumHeight(50)
        quick_start_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        quick_start_btn.clicked.connect(self.quick_clean)
        btn_layout.addWidget(quick_start_btn)
        
        layout.addLayout(btn_layout)
        layout.addStretch()
        
        return page
    
    def create_hide_files_page(self) -> QWidget:
        """Create hide files page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("Hide Files")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #a78bfa;")
        layout.addWidget(title)
        
        # File selection frame
        file_frame = SectionFrame("Select File")
        
        self.hide_file_path = QLineEdit()
        self.hide_file_path.setPlaceholderText("No file selected...")
        self.hide_file_path.setReadOnly(True)
        
        file_btn = QPushButton("Browse...")
        file_btn.clicked.connect(self.browse_hide_file)
        
        file_layout = QHBoxLayout()
        file_layout.addWidget(self.hide_file_path)
        file_layout.addWidget(file_btn)
        
        file_frame.add_layout(file_layout)
        layout.addWidget(file_frame)
        
        # Hiding method frame
        method_frame = SectionFrame("Hiding Method")
        
        self.hide_method = "attributes"
        method_layout = QVBoxLayout()
        
        rb1 = QCheckBox("Standard Attributes (+h +s) - Fast")
        rb1.setChecked(True)
        rb1.stateChanged.connect(lambda: self.on_hide_method_changed("attributes"))
        method_layout.addWidget(rb1)
        
        rb2 = QCheckBox("Deep Hiding (Rename + Move) - More Secure")
        rb2.stateChanged.connect(lambda: self.on_hide_method_changed("deep"))
        method_layout.addWidget(rb2)
        
        rb3 = QCheckBox("Cryptographic (XOR Encryption) - Most Secure")
        rb3.stateChanged.connect(lambda: self.on_hide_method_changed("crypto"))
        method_layout.addWidget(rb3)
        
        method_frame.add_layout(method_layout)
        layout.addWidget(method_frame)
        
        # Action buttons
        btn_layout = QHBoxLayout()
        
        hide_btn = QPushButton("Hide File")
        hide_btn.setMinimumHeight(40)
        hide_btn.clicked.connect(self.hide_file)
        btn_layout.addWidget(hide_btn)
        
        show_btn = QPushButton("Show File")
        show_btn.setMinimumHeight(40)
        show_btn.clicked.connect(self.show_file)
        btn_layout.addWidget(show_btn)
        
        layout.addLayout(btn_layout)
        layout.addStretch()
        
        return page
    
    def create_system_cleaner_page(self) -> QWidget:
        """Create system cleaner page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("System Cleaner")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #a78bfa;")
        layout.addWidget(title)
        
        # Options frame
        options_frame = SectionFrame("Select Components to Clean")
        
        self.clean_options = {}
        options = [
            ("Registry", "registry"),
            ("Temporary Files", "temp"),
            ("Browser Cache & History", "browser"),
            ("Event Logs", "logs"),
        ]
        
        for text, key in options:
            cb = QCheckBox(text)
            cb.setChecked(True)
            self.clean_options[key] = cb
            options_frame.add_widget(cb)
        
        layout.addWidget(options_frame)
        
        # Progress bar
        self.clean_progress = CustomProgressBar("Cleaning Progress")
        layout.addWidget(self.clean_progress)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        clean_btn = QPushButton("Start Cleaning")
        clean_btn.setMinimumHeight(40)
        clean_btn.clicked.connect(self.start_system_clean)
        btn_layout.addWidget(clean_btn)
        
        layout.addLayout(btn_layout)
        layout.addStretch()
        
        return page
    
    def create_eraser_page(self) -> QWidget:
        """Create file eraser page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("Secure File Eraser")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #a78bfa;")
        layout.addWidget(title)
        
        # File selection
        file_frame = SectionFrame("Select File to Erase")
        
        self.erase_file_path = QLineEdit()
        self.erase_file_path.setPlaceholderText("No file selected...")
        self.erase_file_path.setReadOnly(True)
        
        file_btn = QPushButton("Browse...")
        file_btn.clicked.connect(self.browse_erase_file)
        
        file_layout = QHBoxLayout()
        file_layout.addWidget(self.erase_file_path)
        file_layout.addWidget(file_btn)
        
        file_frame.add_layout(file_layout)
        layout.addWidget(file_frame)
        
        # Erasure method
        method_frame = SectionFrame("Erasure Method")
        
        self.erase_method = "zeros"
        method_layout = QVBoxLayout()
        
        rb1 = QCheckBox("Overwrite with Zeros (Fast)")
        rb1.setChecked(True)
        rb1.stateChanged.connect(lambda: self.on_erase_method_changed("zeros"))
        method_layout.addWidget(rb1)
        
        rb2 = QCheckBox("Gutmann Method - 35 Passes (Secure)")
        rb2.stateChanged.connect(lambda: self.on_erase_method_changed("gutmann"))
        method_layout.addWidget(rb2)
        
        rb3 = QCheckBox("Random Data + Rename (Balanced)")
        rb3.stateChanged.connect(lambda: self.on_erase_method_changed("random"))
        method_layout.addWidget(rb3)
        
        method_frame.add_layout(method_layout)
        layout.addWidget(method_frame)
        
        # Progress bar
        self.erase_progress = CustomProgressBar("Erasure Progress")
        layout.addWidget(self.erase_progress)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        erase_btn = QPushButton("Erase File")
        erase_btn.setMinimumHeight(40)
        erase_btn.setStyleSheet("""
            QPushButton {
                background-color: #d32f2f;
            }
            QPushButton:hover {
                background-color: #e53935;
            }
        """)
        erase_btn.clicked.connect(self.erase_file)
        btn_layout.addWidget(erase_btn)
        
        layout.addLayout(btn_layout)
        layout.addStretch()
        
        return page
    
    def create_settings_page(self) -> QWidget:
        """Create settings page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("Settings")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #a78bfa;")
        layout.addWidget(title)
        
        # Language
        lang_frame = SectionFrame("Language")
        lang_combo = QComboBox()
        lang_combo.addItem("English", "en")
        lang_combo.addItem("Русский", "ru")
        lang_combo.setCurrentText("English" if self.language == "en" else "Русский")
        lang_combo.currentIndexChanged.connect(self.on_language_changed)
        lang_frame.add_widget(lang_combo)
        layout.addWidget(lang_frame)
        
        # Theme
        theme_frame = SectionFrame("Theme")
        theme_combo = QComboBox()
        theme_combo.addItem("Purple (Default)", "purple")
        theme_combo.addItem("Dark", "dark")
        theme_combo.addItem("Light", "light")
        theme_combo.setCurrentText("Purple (Default)" if self.theme == "purple" else self.theme.title())
        theme_combo.currentIndexChanged.connect(self.on_theme_changed)
        theme_frame.add_widget(theme_combo)
        layout.addWidget(theme_frame)
        
        # Options
        options_frame = SectionFrame("Options")
        
        self.silent_mode_cb = QCheckBox("Silent Mode (No popups)")
        self.silent_mode_cb.setChecked(self.config.get("silent_mode", False))
        options_frame.add_widget(self.silent_mode_cb)
        
        self.expert_mode_cb = QCheckBox("Expert Mode (Confirm each action)")
        self.expert_mode_cb.setChecked(self.config.get("expert_mode", False))
        options_frame.add_widget(self.expert_mode_cb)
        
        layout.addWidget(options_frame)
        
        # Save button
        save_btn = QPushButton("Save Settings")
        save_btn.setMinimumHeight(40)
        save_btn.clicked.connect(self.save_settings)
        layout.addWidget(save_btn)
        
        layout.addStretch()
        
        return page
    
    def create_about_page(self) -> QWidget:
        """Create about page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("About ST3_Hide")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #a78bfa;")
        layout.addWidget(title)
        
        # About text
        about_text = QLabel(
            "ST3_Hide v2.0.0\n\n"
            "Professional digital footprint cleaning and file hiding tool.\n\n"
            "Developed by ST3 Team\n"
            "For privacy and security enthusiasts.\n\n"
            "Features:\n"
            "• File hiding (Attributes, Deep, Cryptographic)\n"
            "• System cleaning (Registry, Temp, Browser, Logs)\n"
            "• Secure file erasure (Zeros, Gutmann, Random)\n"
            "• Multi-language support\n"
            "• Professional GUI with animations\n"
        )
        about_text.setStyleSheet("color: #b8a8d0; line-height: 1.8;")
        about_text.setWordWrap(True)
        layout.addWidget(about_text)
        
        # Discord link
        discord_btn = QPushButton("Join Discord")
        discord_btn.setMinimumHeight(40)
        discord_btn.clicked.connect(lambda: self.open_discord())
        layout.addWidget(discord_btn)
        
        layout.addStretch()
        
        return page
    
    def browse_hide_file(self):
        """Browse for file to hide"""
        dialog = FileSelectDialog("file", self)
        if dialog.exec():
            self.hide_file_path.setText(dialog.get_path())
    
    def browse_erase_file(self):
        """Browse for file to erase"""
        dialog = FileSelectDialog("file", self)
        if dialog.exec():
            self.erase_file_path.setText(dialog.get_path())
    
    def on_hide_method_changed(self, method: str):
        """Update hide method"""
        self.hide_method = method
    
    def on_erase_method_changed(self, method: str):
        """Update erase method"""
        self.erase_method = method
    
    def hide_file(self):
        """Hide selected file"""
        file_path = self.hide_file_path.text()
        if not file_path:
            QMessageBox.warning(self, "Warning", "Please select a file first")
            return
        
        self.execute_worker("hide_file", {
            "file_path": file_path,
            "method": self.hide_method
        })
    
    def show_file(self):
        """Show hidden file (placeholder)"""
        QMessageBox.information(self, "Info", "Show file feature - select hidden file from system")
    
    def start_system_clean(self):
        """Start system cleaning"""
        operations = [key for key, cb in self.clean_options.items() if cb.isChecked()]
        
        if not operations:
            QMessageBox.warning(self, "Warning", "Please select at least one component to clean")
            return
        
        self.execute_worker("system_clean", {"operations": operations})
    
    def erase_file(self):
        """Erase selected file"""
        file_path = self.erase_file_path.text()
        if not file_path:
            QMessageBox.warning(self, "Warning", "Please select a file first")
            return
        
        reply = QMessageBox.question(
            self, "Confirm",
            f"This will permanently erase: {Path(file_path).name}\n\nThis cannot be undone!",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.execute_worker("erase_file", {
                "file_path": file_path,
                "method": self.erase_method
            })
    
    def quick_clean(self):
        """Execute quick clean with default settings"""
        self.content_stack.setCurrentIndex(2)  # Go to System Cleaner
        self.execute_worker("system_clean", {
            "operations": ["registry", "temp", "browser", "logs"]
        })
    
    def execute_worker(self, operation_type: str, params: Dict):
        """Execute worker thread"""
        self.worker_thread = WorkerThread(operation_type, params)
        self.worker_thread.progress.connect(self.on_progress)
        self.worker_thread.status.connect(self.on_status)
        self.worker_thread.finished.connect(self.on_worker_finished)
        self.worker_thread.start()
    
    def on_progress(self, value: int):
        """Update progress"""
        if hasattr(self, 'clean_progress'):
            self.clean_progress.set_value(value)
        if hasattr(self, 'erase_progress'):
            self.erase_progress.set_value(value)
    
    def on_status(self, status: str):
        """Update status"""
        if hasattr(self, 'clean_progress'):
            self.clean_progress.set_status(status)
        if hasattr(self, 'erase_progress'):
            self.erase_progress.set_status(status)
        
        logger.info(status)
    
    def on_worker_finished(self, success: bool, message: str):
        """Handle worker thread completion"""
        if success:
            QMessageBox.information(self, "Success", message)
            if "cleaned" in message.lower():
                self.stats["items_cleaned"] += 1
                self.stat_cleaned.set_value(str(self.stats["items_cleaned"]))
            elif "hidden" in message.lower():
                self.stats["files_hidden"] += 1
                self.stat_hidden.set_value(str(self.stats["files_hidden"]))
            elif "erased" in message.lower():
                self.stats["files_erased"] += 1
                self.stat_erased.set_value(str(self.stats["files_erased"]))
        else:
            QMessageBox.critical(self, "Error", f"Operation failed: {message}")
    
    def on_language_changed(self, index):
        """Change language"""
        pass
    
    def on_theme_changed(self, index):
        """Change theme"""
        pass
    
    def save_settings(self):
        """Save settings to config"""
        self.config["silent_mode"] = self.silent_mode_cb.isChecked()
        self.config["expert_mode"] = self.expert_mode_cb.isChecked()
        save_config(self.config)
        QMessageBox.information(self, "Success", "Settings saved")
    
    def open_discord(self):
        """Open Discord in browser"""
        import webbrowser
        webbrowser.open("https://discord.gg/nQWYYT4frU")
    
    def apply_styles(self):
        """Apply stylesheet"""
        self.setStyleSheet(get_stylesheet(self.theme))
