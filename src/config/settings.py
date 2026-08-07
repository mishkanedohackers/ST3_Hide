#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Settings management for ST3_Hide"""

import json
from pathlib import Path
from typing import Dict, Any

CONFIG_FILE = Path.cwd() / "config.json"

DEFAULT_CONFIG = {
    "language": "en",
    "theme": "purple",
    "silent_mode": False,
    "expert_mode": False,
    "auto_log": True,
    "log_path": "./ST3_Hide.log",
    "hotkeys": {
        "quick_clean": "Ctrl+Alt+C",
        "show_hide_window": "Ctrl+Alt+H"
    },
    "exclusions": [],
    "browser_list": [
        "Chrome", "Edge", "Firefox", "Opera", "Brave", "Yandex", 
        "Vivaldi", "Torch", "Sleipnir", "Maxthon"
    ],
    "auto_schedule": {
        "enabled": False,
        "interval": "weekly",
        "time": "03:00"
    }
}

def load_config() -> Dict[str, Any]:
    """Load configuration from file or create default"""
    try:
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)
                # Merge with defaults to handle missing keys
                merged = {**DEFAULT_CONFIG, **config}
                return merged
    except Exception:
        pass
    
    # Create default config
    save_config(DEFAULT_CONFIG)
    return DEFAULT_CONFIG.copy()

def save_config(config: Dict[str, Any]) -> bool:
    """Save configuration to file"""
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        return True
    except Exception:
        return False

def get_setting(key: str, default=None) -> Any:
    """Get specific setting value"""
    config = load_config()
    return config.get(key, default)

def set_setting(key: str, value: Any) -> bool:
    """Set specific setting value"""
    config = load_config()
    config[key] = value
    return save_config(config)
