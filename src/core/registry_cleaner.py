#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registry cleaning operations"""

import winreg
import subprocess
from typing import List, Tuple

from utils.logger import get_logger

logger = get_logger()

class RegistryCleaner:
    """Handle Windows registry cleaning"""
    
    @staticmethod
    def clean_recent_docs() -> Tuple[bool, int]:
        """Clean recent documents from registry"""
        try:
            keys_deleted = 0
            # Clear RecentDocs
            try:
                reg_path = r"Software\Microsoft\Windows\CurrentVersion\Explorer\RecentDocs"
                reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
                key = winreg.OpenKey(reg, reg_path, 0, winreg.KEY_WRITE)
                
                # Get all values
                i = 0
                while True:
                    try:
                        value_name = winreg.EnumValueEx(key, i)[0]
                        winreg.DeleteValue(key, value_name)
                        keys_deleted += 1
                    except OSError:
                        break
                    i += 1
                
                winreg.CloseKey(key)
            except Exception as e:
                logger.warning(f"Failed to clean RecentDocs: {e}")
            
            logger.info(f"Cleaned recent docs: {keys_deleted} entries")
            return True, keys_deleted
        except Exception as e:
            logger.error(f"Exception in clean_recent_docs: {e}")
            return False, 0
    
    @staticmethod
    def clean_run_mru() -> Tuple[bool, int]:
        """Clean RunMRU from registry"""
        try:
            keys_deleted = 0
            try:
                reg_path = r"Software\Microsoft\Windows\CurrentVersion\Explorer\RunMRU"
                reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
                key = winreg.OpenKey(reg, reg_path, 0, winreg.KEY_WRITE)
                
                i = 0
                while True:
                    try:
                        value_name = winreg.EnumValueEx(key, i)[0]
                        if value_name != "MRUList":
                            winreg.DeleteValue(key, value_name)
                            keys_deleted += 1
                    except OSError:
                        break
                    i += 1
                
                winreg.CloseKey(key)
            except Exception as e:
                logger.warning(f"Failed to clean RunMRU: {e}")
            
            logger.info(f"Cleaned RunMRU: {keys_deleted} entries")
            return True, keys_deleted
        except Exception as e:
            logger.error(f"Exception in clean_run_mru: {e}")
            return False, 0
    
    @staticmethod
    def clean_user_assist() -> Tuple[bool, int]:
        """Clean UserAssist from registry"""
        try:
            keys_deleted = 0
            try:
                reg_path = r"Software\Microsoft\Windows\CurrentVersion\Explorer\UserAssist"
                reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
                key = winreg.OpenKey(reg, reg_path, 0, winreg.KEY_WRITE)
                
                # Enumerate subkeys
                i = 0
                while True:
                    try:
                        subkey_name = winreg.EnumKey(key, i)
                        subkey = winreg.OpenKey(key, subkey_name, 0, winreg.KEY_WRITE)
                        
                        j = 0
                        while True:
                            try:
                                value_name = winreg.EnumValueEx(subkey, j)[0]
                                winreg.DeleteValue(subkey, value_name)
                                keys_deleted += 1
                            except OSError:
                                break
                            j += 1
                        
                        winreg.CloseKey(subkey)
                    except OSError:
                        break
                    i += 1
                
                winreg.CloseKey(key)
            except Exception as e:
                logger.warning(f"Failed to clean UserAssist: {e}")
            
            logger.info(f"Cleaned UserAssist: {keys_deleted} entries")
            return True, keys_deleted
        except Exception as e:
            logger.error(f"Exception in clean_user_assist: {e}")
            return False, 0
    
    @staticmethod
    def clean_uninstall_entries() -> Tuple[bool, int]:
        """Clean entries for uninstalled programs"""
        try:
            keys_deleted = 0
            try:
                reg_path = r"Software\Microsoft\Windows\CurrentVersion\Uninstall"
                reg = winreg.ConnectRegistry(None, winreg.HKEY_LOCAL_MACHINE)
                key = winreg.OpenKey(reg, reg_path, 0, winreg.KEY_READ)
                
                subkeys_to_delete = []
                i = 0
                while True:
                    try:
                        subkey_name = winreg.EnumKey(key, i)
                        subkey = winreg.OpenKey(key, subkey_name)
                        
                        # Check if UninstallString exists
                        try:
                            winreg.QueryValueEx(subkey, "UninstallString")
                        except OSError:
                            subkeys_to_delete.append(subkey_name)
                        
                        winreg.CloseKey(subkey)
                    except OSError:
                        break
                    i += 1
                
                winreg.CloseKey(key)
                
                # Delete subkeys
                key = winreg.OpenKey(reg, reg_path, 0, winreg.KEY_WRITE)
                for subkey_name in subkeys_to_delete:
                    try:
                        winreg.DeleteKey(key, subkey_name)
                        keys_deleted += 1
                    except:
                        pass
                
                winreg.CloseKey(key)
            except Exception as e:
                logger.warning(f"Failed to clean uninstall entries: {e}")
            
            logger.info(f"Cleaned uninstall entries: {keys_deleted} entries")
            return True, keys_deleted
        except Exception as e:
            logger.error(f"Exception in clean_uninstall_entries: {e}")
            return False, 0
