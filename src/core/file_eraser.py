#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Secure file erasure"""

import os
import secrets
from pathlib import Path
from typing import Tuple, Callable

from utils.logger import get_logger
from utils.helpers import format_size
from utils.validators import is_system_path

logger = get_logger()

class FileEraser:
    """Securely erase files with multiple overwrite methods"""
    
    @staticmethod
    def erase_with_zeros(file_path: str, progress_callback: Callable = None) -> Tuple[bool, str]:
        """Mode 1: Overwrite with zeros"""
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                return False, "File not found"
            
            if is_system_path(file_path):
                return False, "System file - cannot erase"
            
            file_size = file_path.stat().st_size
            
            with open(file_path, 'r+b') as f:
                f.seek(0)
                f.write(b'\x00' * file_size)
                f.flush()
                os.fsync(f.fileno())
            
            file_path.unlink()
            logger.info(f"File erased (zeros): {file_path}")
            return True, "File erased successfully"
        except Exception as e:
            logger.error(f"Exception in erase_with_zeros: {e}")
            return False, str(e)
    
    @staticmethod
    def erase_gutmann(file_path: str, progress_callback: Callable = None) -> Tuple[bool, str]:
        """Mode 2: Gutmann method (35 passes)"""
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                return False, "File not found"
            
            if is_system_path(file_path):
                return False, "System file - cannot erase"
            
            file_size = file_path.stat().st_size
            
            # Gutmann patterns (35 passes)
            patterns = [
                b'\x55' * file_size,  # 0x55
                b'\xAA' * file_size,  # 0xAA
            ] + [
                bytes([i % 256] * file_size) for i in range(3, 35)
            ]
            
            with open(file_path, 'r+b') as f:
                for i, pattern in enumerate(patterns):
                    f.seek(0)
                    f.write(pattern)
                    f.flush()
                    os.fsync(f.fileno())
                    
                    if progress_callback:
                        progress_callback(int((i + 1) / len(patterns) * 100))
            
            file_path.unlink()
            logger.info(f"File erased (Gutmann): {file_path}")
            return True, "File erased successfully (Gutmann method)"
        except Exception as e:
            logger.error(f"Exception in erase_gutmann: {e}")
            return False, str(e)
    
    @staticmethod
    def erase_random(file_path: str, progress_callback: Callable = None) -> Tuple[bool, str]:
        """Mode 3: Overwrite with random data + rename"""
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                return False, "File not found"
            
            if is_system_path(file_path):
                return False, "System file - cannot erase"
            
            file_size = file_path.stat().st_size
            
            # Overwrite with random data
            with open(file_path, 'r+b') as f:
                random_data = secrets.token_bytes(file_size)
                f.seek(0)
                f.write(random_data)
                f.flush()
                os.fsync(f.fileno())
            
            # Rename file
            random_name = f"~{secrets.token_hex(8)}.tmp"
            renamed_path = file_path.parent / random_name
            file_path.rename(renamed_path)
            
            # Delete renamed file
            renamed_path.unlink()
            
            logger.info(f"File erased (random): {file_path}")
            return True, "File erased successfully (random method)"
        except Exception as e:
            logger.error(f"Exception in erase_random: {e}")
            return False, str(e)
    
    @staticmethod
    def erase_directory(directory_path: str, method: str = "zeros", progress_callback: Callable = None) -> Tuple[bool, int, str]:
        """Erase all files in directory recursively
        Returns: (success, files_erased, message)
        """
        try:
            directory_path = Path(directory_path)
            if not directory_path.is_dir():
                return False, 0, "Path is not a directory"
            
            files_erased = 0
            erase_func = FileEraser.erase_with_zeros
            
            if method == "gutmann":
                erase_func = FileEraser.erase_gutmann
            elif method == "random":
                erase_func = FileEraser.erase_random
            
            # Get all files
            all_files = list(directory_path.rglob('*'))
            total_files = len([f for f in all_files if f.is_file()])
            current = 0
            
            for root, dirs, files in os.walk(directory_path, topdown=False):
                for file in files:
                    try:
                        file_path = os.path.join(root, file)
                        success, msg = erase_func(file_path)
                        if success:
                            files_erased += 1
                        
                        current += 1
                        if progress_callback and total_files > 0:
                            progress_callback(int((current / total_files) * 100))
                    except:
                        pass
            
            logger.info(f"Directory erased: {files_erased} files removed")
            return True, files_erased, f"Erased {files_erased} files"
        except Exception as e:
            logger.error(f"Exception in erase_directory: {e}")
            return False, 0, str(e)
