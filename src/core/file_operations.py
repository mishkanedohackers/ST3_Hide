#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""File operations: hiding, showing, and cryptographic operations"""

import os
import subprocess
from pathlib import Path
from typing import Union, Tuple
from Crypto.Cipher import XOR
import secrets

from utils.logger import get_logger
from utils.validators import is_valid_path, is_system_path

logger = get_logger()

class FileOperations:
    """Handle file hiding and showing operations"""
    
    HIDDEN_FILES_DIR = Path.home() / ".st3hide"
    
    @staticmethod
    def ensure_hidden_dir():
        """Ensure hidden directory exists"""
        try:
            FileOperations.HIDDEN_FILES_DIR.mkdir(parents=True, exist_ok=True)
            # Hide the directory
            os.system(f'attrib +h +s "{FileOperations.HIDDEN_FILES_DIR}"')
            logger.info(f"Hidden directory ensured: {FileOperations.HIDDEN_FILES_DIR}")
            return True
        except Exception as e:
            logger.error(f"Failed to create hidden directory: {e}")
            return False
    
    @staticmethod
    def hide_file_attributes(file_path: Union[str, Path]) -> Tuple[bool, str]:
        """Mode 1: Hide file using Windows attributes"""
        try:
            file_path = Path(file_path)
            if not is_valid_path(file_path):
                return False, "File not found"
            
            # Set hidden and system attributes
            result = os.system(f'attrib +h +s "{file_path}"')
            
            if result == 0:
                logger.info(f"File hidden (attributes): {file_path}")
                return True, "File hidden successfully"
            else:
                logger.error(f"Failed to hide file (attributes): {file_path}")
                return False, "Failed to set attributes"
        except Exception as e:
            logger.error(f"Exception in hide_file_attributes: {e}")
            return False, str(e)
    
    @staticmethod
    def show_file_attributes(file_path: Union[str, Path]) -> Tuple[bool, str]:
        """Show file hidden with attributes"""
        try:
            file_path = Path(file_path)
            result = os.system(f'attrib -h -s "{file_path}"')
            
            if result == 0:
                logger.info(f"File shown (attributes): {file_path}")
                return True, "File shown successfully"
            else:
                return False, "Failed to remove attributes"
        except Exception as e:
            logger.error(f"Exception in show_file_attributes: {e}")
            return False, str(e)
    
    @staticmethod
    def hide_file_deep(file_path: Union[str, Path], new_name: str = None) -> Tuple[bool, str]:
        """Mode 2: Deep hiding with renaming and extension change"""
        try:
            file_path = Path(file_path)
            if not is_valid_path(file_path):
                return False, "File not found"
            
            # Create hidden directory
            FileOperations.ensure_hidden_dir()
            
            # Generate new name
            if not new_name:
                new_name = f"~{secrets.token_hex(8)}.tmp"
            
            new_path = FileOperations.HIDDEN_FILES_DIR / new_name
            
            # Copy file to hidden location
            import shutil
            shutil.copy2(file_path, new_path)
            
            # Delete original
            file_path.unlink()
            
            # Hide the file
            os.system(f'attrib +h +s "{new_path}"')
            
            logger.info(f"File deep hidden: {file_path} -> {new_path}")
            return True, f"File hidden: {new_path}"
        except Exception as e:
            logger.error(f"Exception in hide_file_deep: {e}")
            return False, str(e)
    
    @staticmethod
    def hide_file_crypto(file_path: Union[str, Path]) -> Tuple[bool, str]:
        """Mode 3: Cryptographic hiding with XOR encryption"""
        try:
            file_path = Path(file_path)
            if not is_valid_path(file_path):
                return False, "File not found"
            
            FileOperations.ensure_hidden_dir()
            
            # Read original file
            with open(file_path, 'rb') as f:
                data = f.read()
            
            # Generate random key
            key = secrets.token_bytes(32)
            
            # Encrypt with XOR
            cipher = XOR.new(key)
            encrypted_data = cipher.encrypt(data)
            
            # Save encrypted file
            encrypted_name = f"~{secrets.token_hex(8)}.enc"
            encrypted_path = FileOperations.HIDDEN_FILES_DIR / encrypted_name
            
            with open(encrypted_path, 'wb') as f:
                f.write(encrypted_data)
            
            # Save key in metadata file
            key_file = encrypted_path.with_suffix('.key')
            with open(key_file, 'wb') as f:
                f.write(key)
            
            # Hide files
            os.system(f'attrib +h +s "{encrypted_path}"')
            os.system(f'attrib +h +s "{key_file}"')
            
            # Delete original
            file_path.unlink()
            
            logger.info(f"File crypto hidden: {file_path}")
            return True, f"File encrypted and hidden: {encrypted_path}"
        except Exception as e:
            logger.error(f"Exception in hide_file_crypto: {e}")
            return False, str(e)
    
    @staticmethod
    def unhide_file_crypto(encrypted_path: Union[str, Path], restore_path: Union[str, Path]) -> Tuple[bool, str]:
        """Restore cryptographically hidden file"""
        try:
            encrypted_path = Path(encrypted_path)
            restore_path = Path(restore_path)
            
            if not encrypted_path.exists():
                return False, "Encrypted file not found"
            
            key_file = encrypted_path.with_suffix('.key')
            if not key_file.exists():
                return False, "Key file not found"
            
            # Read key
            with open(key_file, 'rb') as f:
                key = f.read()
            
            # Read encrypted data
            with open(encrypted_path, 'rb') as f:
                encrypted_data = f.read()
            
            # Decrypt
            cipher = XOR.new(key)
            decrypted_data = cipher.decrypt(encrypted_data)
            
            # Save decrypted file
            with open(restore_path, 'wb') as f:
                f.write(decrypted_data)
            
            logger.info(f"File crypto unhidden: {restore_path}")
            return True, f"File restored: {restore_path}"
        except Exception as e:
            logger.error(f"Exception in unhide_file_crypto: {e}")
            return False, str(e)
