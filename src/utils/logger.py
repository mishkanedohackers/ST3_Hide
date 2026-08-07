#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Logging module for ST3_Hide"""

import logging
import sys
from pathlib import Path
from datetime import datetime

LOG_FILE = Path.cwd() / "ST3_Hide.log"

def setup_logger(name="ST3_Hide", level=logging.INFO):
    """Setup logger for the application"""
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Remove existing handlers
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
    
    # Format for logs
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # File handler
    try:
        file_handler = logging.FileHandler(LOG_FILE, encoding='utf-8')
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except Exception as e:
        print(f"Failed to create file handler: {e}", file=sys.stderr)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    return logger

def get_logger(name="ST3_Hide"):
    """Get existing logger"""
    return logging.getLogger(name)
