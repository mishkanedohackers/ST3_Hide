#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Temporary file cleaning operations"""

import os
import shutil
from pathlib import Path
from typing import Tuple

from utils.logger import get_logger
from utils.helpers import get_directory_size, format_size

logger = get_logger()

class TempCleaner:
    """Clean temporary files from system"""
    
    @staticmethod
    def clean_windows_temp() -> Tuple[bool, int, int]:
        """Clean Windows temp directories
        Returns: (success, files_deleted, size_freed_bytes)
        """
        try:
            files_deleted = 0
            size_freed = 0
            
            temp_dirs = [
                os.path.expandvars(r"%TEMP%"),
                os.path.expandvars(r"%WINDIR%\Temp"),
                os.path.expandvars(r"%LOCALAPPDATA%\Temp"),
            ]
            
            for temp_dir in temp_dirs:
                if not os.path.exists(temp_dir):
                    continue
                
                try:
                    for root, dirs, files in os.walk(temp_dir, topdown=False):
                        for file in files:
                            try:
                                file_path = os.path.join(root, file)
                                size_freed += os.path.getsize(file_path)
                                os.remove(file_path)
                                files_deleted += 1
                            except:
                                pass
                        
                        for directory in dirs:
                            try:
                                dir_path = os.path.join(root, directory)
                                if os.path.isdir(dir_path):
                                    shutil.rmtree(dir_path)
                            except:
                                pass
                except Exception as e:
                    logger.warning(f"Failed to clean {temp_dir}: {e}")
            
            logger.info(f"Cleaned temp: {files_deleted} files, {format_size(size_freed)}")
            return True, files_deleted, size_freed
        except Exception as e:
            logger.error(f"Exception in clean_windows_temp: {e}")
            return False, 0, 0
    
    @staticmethod
    def clean_prefetch() -> Tuple[bool, int, int]:
        """Clean prefetch cache"""
        try:
            files_deleted = 0
            size_freed = 0
            
            prefetch_dir = os.path.expandvars(r"%WINDIR%\Prefetch")
            if not os.path.exists(prefetch_dir):
                return True, 0, 0
            
            try:
                for file in os.listdir(prefetch_dir):
                    try:
                        file_path = os.path.join(prefetch_dir, file)
                        if file.endswith('.pf'):
                            size_freed += os.path.getsize(file_path)
                            os.remove(file_path)
                            files_deleted += 1
                    except:
                        pass
            except Exception as e:
                logger.warning(f"Failed to clean prefetch: {e}")
            
            logger.info(f"Cleaned prefetch: {files_deleted} files, {format_size(size_freed)}")
            return True, files_deleted, size_freed
        except Exception as e:
            logger.error(f"Exception in clean_prefetch: {e}")
            return False, 0, 0
    
    @staticmethod
    def empty_recycle_bin() -> Tuple[bool, str]:
        """Empty recycle bin"""
        try:
            os.system('rd /s /q "%systemdrive%\\$Recycle.bin"')
            logger.info("Recycle bin emptied")
            return True, "Recycle bin emptied"
        except Exception as e:
            logger.error(f"Failed to empty recycle bin: {e}")
            return False, str(e)
    
    @staticmethod
    def clean_windows_update_cache() -> Tuple[bool, int, int]:
        """Clean Windows Update cache"""
        try:
            files_deleted = 0
            size_freed = 0
            
            cache_dir = os.path.expandvars(r"%WINDIR%\SoftwareDistribution\Download")
            if not os.path.exists(cache_dir):
                return True, 0, 0
            
            try:
                for file in os.listdir(cache_dir):
                    try:
                        file_path = os.path.join(cache_dir, file)
                        size_freed += os.path.getsize(file_path)
                        os.remove(file_path)
                        files_deleted += 1
                    except:
                        pass
            except Exception as e:
                logger.warning(f"Failed to clean update cache: {e}")
            
            logger.info(f"Cleaned update cache: {files_deleted} files, {format_size(size_freed)}")
            return True, files_deleted, size_freed
        except Exception as e:
            logger.error(f"Exception in clean_windows_update_cache: {e}")
            return False, 0, 0
