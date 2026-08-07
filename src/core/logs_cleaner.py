#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Event logs and application logs cleaning"""

import os
import subprocess
from pathlib import Path
from typing import Tuple

from utils.logger import get_logger

logger = get_logger()

class LogsCleaner:
    """Clean system and application logs"""
    
    SYSTEM_LOG_PATHS = [
        r"%WINDIR%\System32\winevt\Logs",
    ]
    
    ANTIVIRUS_LOG_PATHS = {
        "Windows Defender": r"%ProgramData%\Microsoft\Windows Defender\Support",
        "Kaspersky": r"%ProgramFiles%\Kaspersky Lab",
        "Bitdefender": r"%ProgramData%\Bitdefender",
        "Avast": r"%ProgramData%\Avast",
        "AVG": r"%ProgramData%\AVG",
        "Norton": r"%ProgramData%\Norton",
        "McAfee": r"%ProgramData%\McAfee",
        "ESET": r"%ProgramData%\ESET",
    }
    
    ANTICHEAT_LOG_PATHS = {
        "EAC": r"%ProgramData%\EasyAntiCheat",
        "BattlEye": r"%ProgramData%\BattlEye",
        "VAC": r"%USERPROFILE%\AppData\Local\Valve\Steam",
    }
    
    @staticmethod
    def clear_event_logs() -> Tuple[bool, int]:
        """Clear Windows Event Logs"""
        try:
            logs_cleared = 0
            event_logs = [
                "Application",
                "Security",
                "System",
                "Setup",
            ]
            
            for log_name in event_logs:
                try:
                    result = os.system(f'wevtutil cl "{log_name}"')
                    if result == 0:
                        logs_cleared += 1
                        logger.info(f"Cleared event log: {log_name}")
                except Exception as e:
                    logger.warning(f"Failed to clear {log_name} log: {e}")
            
            return True, logs_cleared
        except Exception as e:
            logger.error(f"Exception in clear_event_logs: {e}")
            return False, 0
    
    @staticmethod
    def clean_antivirus_logs() -> Tuple[bool, int]:
        """Clean antivirus logs"""
        try:
            files_deleted = 0
            
            for av_name, log_path in LogsCleaner.ANTIVIRUS_LOG_PATHS.items():
                expanded_path = os.path.expandvars(log_path)
                if os.path.exists(expanded_path):
                    try:
                        for root, dirs, files in os.walk(expanded_path, topdown=False):
                            for file in files:
                                if file.endswith(('.log', '.txt', '.dat')):
                                    try:
                                        file_path = os.path.join(root, file)
                                        os.remove(file_path)
                                        files_deleted += 1
                                    except:
                                        pass
                    except Exception as e:
                        logger.warning(f"Failed to clean {av_name} logs: {e}")
            
            logger.info(f"Cleaned antivirus logs: {files_deleted} files")
            return True, files_deleted
        except Exception as e:
            logger.error(f"Exception in clean_antivirus_logs: {e}")
            return False, 0
    
    @staticmethod
    def clean_anticheat_logs() -> Tuple[bool, int]:
        """Clean anticheat logs"""
        try:
            files_deleted = 0
            
            for ac_name, log_path in LogsCleaner.ANTICHEAT_LOG_PATHS.items():
                expanded_path = os.path.expandvars(log_path)
                if os.path.exists(expanded_path):
                    try:
                        for root, dirs, files in os.walk(expanded_path, topdown=False):
                            for file in files:
                                if file.endswith(('.log', '.txt', '.dat')):
                                    try:
                                        file_path = os.path.join(root, file)
                                        os.remove(file_path)
                                        files_deleted += 1
                                    except:
                                        pass
                    except Exception as e:
                        logger.warning(f"Failed to clean {ac_name} logs: {e}")
            
            logger.info(f"Cleaned anticheat logs: {files_deleted} files")
            return True, files_deleted
        except Exception as e:
            logger.error(f"Exception in clean_anticheat_logs: {e}")
            return False, 0
