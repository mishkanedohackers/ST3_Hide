#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ST3_Hide - Professional digital footprint cleaning and file hiding tool
Entry point for the application
"""

import sys
import os
import ctypes
import logging
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import Qt

from ui.main_window import ST3HideMainWindow
from utils.logger import setup_logger
from config.settings import load_config

def is_admin():
    """Check if program is running with administrator privileges"""
    try:
        return ctypes.windll.shell.IsUserAnAdmin()
    except:
        return False

def main():
    """Main entry point"""
    # Setup logging
    logger = setup_logger()
    logger.info("=" * 60)
    logger.info("ST3_Hide Application Starting")
    logger.info("=" * 60)
    
    # Check for admin privileges
    if not is_admin():
        logger.warning("Application is NOT running with administrator privileges")
        app = QApplication(sys.argv)
        
        msg_box = QMessageBox()
        msg_box.setWindowTitle("Administrator Required")
        msg_box.setText(
            "ST3_Hide requires administrator privileges to function properly.\n\n"
            "Please restart the application with administrator rights."
        )
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.setIcon(QMessageBox.Icon.Warning)
        msg_box.exec()
        sys.exit(1)
    
    logger.info("Administrator privileges confirmed")
    
    # Load configuration
    try:
        config = load_config()
        logger.info(f"Configuration loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load configuration: {e}")
        config = {}
    
    # Create application
    app = QApplication(sys.argv)
    app.setApplicationName("ST3_Hide")
    app.setApplicationVersion("2.0.0")
    
    try:
        # Create and show main window
        window = ST3HideMainWindow(config)
        window.show()
        
        logger.info("Main window created and shown")
        
        # Run application
        sys.exit(app.exec())
        
    except Exception as e:
        logger.error(f"Critical error in main application: {e}", exc_info=True)
        
        msg_box = QMessageBox()
        msg_box.setWindowTitle("Error")
        msg_box.setText(f"Critical error: {str(e)}\n\nCheck ST3_Hide.log for details")
        msg_box.setIcon(QMessageBox.Icon.Critical)
        msg_box.exec()
        
        sys.exit(1)

if __name__ == "__main__":
    main()
