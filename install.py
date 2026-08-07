#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ST3_Hide Installation Script
Installs dependencies and sets up the application
"""

import sys
import subprocess
import os
from pathlib import Path

def run_command(cmd, description):
    """Run a shell command and report status"""
    print(f"\n{'='*60}")
    print(f"➤ {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=False, text=True)
        if result.returncode == 0:
            print(f"✓ {description} - SUCCESS")
            return True
        else:
            print(f"✗ {description} - FAILED")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def main():
    """Main installation routine"""
    print("\n" + "="*60)
    print("ST3_Hide - Professional Digital Footprint Cleaner")
    print("Installation Script")
    print("="*60)
    
    # Check Python version
    print(f"\n✓ Python Version: {sys.version}")
    
    if sys.version_info < (3, 9):
        print("✗ Python 3.9+ is required!")
        sys.exit(1)
    
    # Check if running on Windows
    if sys.platform != "win32":
        print("✗ This application requires Windows!")
        sys.exit(1)
    
    # Install pip packages
    print("\n" + "="*60)
    print("Installing Python Dependencies...")
    print("="*60)
    
    if not run_command(
        f'"{sys.executable}" -m pip install --upgrade pip',
        "Upgrading pip"
    ):
        print("Warning: Failed to upgrade pip, continuing anyway...")
    
    requirements_file = Path(__file__).parent / "requirements.txt"
    
    if not run_command(
        f'"{sys.executable}" -m pip install -r "{requirements_file}"',
        "Installing required packages from requirements.txt"
    ):
        print("✗ Failed to install dependencies!")
        sys.exit(1)
    
    # Create necessary directories
    print("\n" + "="*60)
    print("Creating directories...")
    print("="*60)
    
    directories = [
        "src/ui",
        "src/core",
        "src/config",
        "src/utils",
        "resources/icons",
        "resources/themes",
        "docs",
        "tests"
    ]
    
    for directory in directories:
        path = Path(__file__).parent / directory
        path.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created: {directory}")
    
    # Download PyInstaller spec if building exe
    print("\n" + "="*60)
    print("Installation Complete!")
    print("="*60)
    
    print("\n✓ ST3_Hide has been successfully installed!")
    print("\nNext steps:")
    print("1. Run: python main.py")
    print("2. Make sure to run with Administrator privileges")
    print("3. Configure settings in the application")
    print("\nFor more information, see README.md or docs/")
    print("\nJoin our Discord: https://discord.gg/nQWYYT4frU")

if __name__ == "__main__":
    main()
