#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Browser cache and history cleaning"""

import os
import shutil
from pathlib import Path
from typing import Dict, Tuple

from utils.logger import get_logger
from utils.helpers import format_size

logger = get_logger()

class BrowserCleaner:
    """Clean browser data from all installed browsers"""
    
    BROWSERS = {
        "Chrome": {
            "paths": [r"%LOCALAPPDATA%\Google\Chrome\User Data"],
            "cache_folders": ["Cache", "Code Cache", "Cache2/entries"],
            "data_folders": ["Default", "Profile*"],
        },
        "Edge": {
            "paths": [r"%LOCALAPPDATA%\Microsoft\Edge\User Data"],
            "cache_folders": ["Cache", "Code Cache"],
            "data_folders": ["Default", "Profile*"],
        },
        "Firefox": {
            "paths": [r"%APPDATA%\Mozilla\Firefox\Profiles"],
            "cache_folders": ["cache2", "OfflineCache"],
            "data_folders": [],
        },
        "Opera": {
            "paths": [r"%APPDATA%\Opera Software\Opera Stable"],
            "cache_folders": ["Cache"],
            "data_folders": [],
        },
        "Brave": {
            "paths": [r"%LOCALAPPDATA%\BraveSoftware\Brave-Browser\User Data"],
            "cache_folders": ["Cache", "Code Cache"],
            "data_folders": ["Default"],
        },
        "Yandex": {
            "paths": [r"%LOCALAPPDATA%\Yandex\YandexBrowser\User Data"],
            "cache_folders": ["Cache"],
            "data_folders": ["Default"],
        },
    }
    
    @staticmethod
    def clean_browser(browser_name: str) -> Tuple[bool, int, int]:
        """Clean specific browser cache and data
        Returns: (success, files_deleted, size_freed_bytes)
        """
        try:
            if browser_name not in BrowserCleaner.BROWSERS:
                logger.warning(f"Unknown browser: {browser_name}")
                return False, 0, 0
            
            files_deleted = 0
            size_freed = 0
            browser_config = BrowserCleaner.BROWSERS[browser_name]
            
            for base_path in browser_config["paths"]:
                expanded_path = os.path.expandvars(base_path)
                if not os.path.exists(expanded_path):
                    continue
                
                # Clean cache folders
                for cache_folder in browser_config["cache_folders"]:
                    cache_path = os.path.join(expanded_path, cache_folder)
                    if os.path.exists(cache_path):
                        try:
                            result = BrowserCleaner._remove_directory_contents(cache_path)
                            files_deleted += result[0]
                            size_freed += result[1]
                        except Exception as e:
                            logger.warning(f"Failed to clean {browser_name} cache: {e}")
            
            logger.info(f"Cleaned {browser_name}: {files_deleted} files, {format_size(size_freed)}")
            return True, files_deleted, size_freed
        except Exception as e:
            logger.error(f"Exception in clean_browser: {e}")
            return False, 0, 0
    
    @staticmethod
    def clean_all_browsers() -> Tuple[bool, Dict[str, Tuple[int, int]]]:
        """Clean all installed browsers
        Returns: (success, dict of {browser_name: (files_deleted, size_freed)})
        """
        results = {}
        for browser_name in BrowserCleaner.BROWSERS.keys():
            success, files, size = BrowserCleaner.clean_browser(browser_name)
            if success:
                results[browser_name] = (files, size)
        
        logger.info(f"Cleaned all browsers: {len(results)} browsers processed")
        return True, results
    
    @staticmethod
    def _remove_directory_contents(directory: str) -> Tuple[int, int]:
        """Remove all contents of a directory
        Returns: (files_deleted, size_freed_bytes)
        """
        files_deleted = 0
        size_freed = 0
        
        try:
            for root, dirs, files in os.walk(directory, topdown=False):
                for file in files:
                    try:
                        file_path = os.path.join(root, file)
                        size_freed += os.path.getsize(file_path)
                        os.remove(file_path)
                        files_deleted += 1
                    except:
                        pass
                
                for dir_name in dirs:
                    try:
                        dir_path = os.path.join(root, dir_name)
                        shutil.rmtree(dir_path)
                    except:
                        pass
        except:
            pass
        
        return files_deleted, size_freed
