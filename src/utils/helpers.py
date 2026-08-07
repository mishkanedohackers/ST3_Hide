#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Helper functions for ST3_Hide"""

import os
import shutil
from pathlib import Path
from typing import Union, List

def format_size(bytes_size: int) -> str:
    """Format bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} PB"

def safe_remove(path: Union[str, Path]) -> bool:
    """Safely remove file or directory"""
    try:
        path = Path(path)
        if path.is_file():
            path.unlink()
            return True
        elif path.is_dir():
            shutil.rmtree(path)
            return True
        return False
    except Exception:
        return False

def get_directory_size(path: Union[str, Path]) -> int:
    """Get total size of directory in bytes"""
    try:
        path = Path(path)
        if not path.exists():
            return 0
        
        total_size = 0
        for entry in path.rglob('*'):
            if entry.is_file():
                total_size += entry.stat().st_size
        return total_size
    except Exception:
        return 0

def file_exists(path: Union[str, Path]) -> bool:
    """Check if file or directory exists"""
    return Path(path).exists()

def get_file_count(directory: Union[str, Path]) -> int:
    """Count files in directory recursively"""
    try:
        path = Path(directory)
        return len([f for f in path.rglob('*') if f.is_file()])
    except Exception:
        return 0
