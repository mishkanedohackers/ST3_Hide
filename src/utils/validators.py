#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validation utilities for ST3_Hide"""

from pathlib import Path
from typing import Union

def is_valid_path(path: Union[str, Path]) -> bool:
    """Validate if path exists and is accessible"""
    try:
        p = Path(path)
        return p.exists()
    except Exception:
        return False

def is_valid_file(path: Union[str, Path]) -> bool:
    """Check if path is a valid file"""
    try:
        p = Path(path)
        return p.is_file()
    except Exception:
        return False

def is_valid_directory(path: Union[str, Path]) -> bool:
    """Check if path is a valid directory"""
    try:
        p = Path(path)
        return p.is_dir()
    except Exception:
        return False

def is_system_path(path: Union[str, Path]) -> bool:
    """Check if path is a critical system path that shouldn't be deleted"""
    critical_paths = [
        'C:\\Windows',
        'C:\\Program Files',
        'C:\\Program Files (x86)',
        'C:\\ProgramData',
        'C:\\Users',
    ]
    try:
        p = Path(path).resolve()
        for critical in critical_paths:
            if str(p).lower().startswith(critical.lower()):
                return True
        return False
    except Exception:
        return True  # Default to safe side
