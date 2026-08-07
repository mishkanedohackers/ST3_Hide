#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Language strings for ST3_Hide"""

LANGUAGES = {
    "en": {
        "title": "ST3_Hide - Digital Footprint Cleaner",
        "version": "Version 2.0.0",
        "dashboard": "Dashboard",
        "hide_files": "Hide Files",
        "system_cleaner": "System Cleaner",
        "eraser": "Eraser",
        "settings": "Settings",
        "about": "About",
        "start": "Start",
        "stop": "Stop",
        "clean": "Clean",
        "cancel": "Cancel",
        "save": "Save",
        "close": "Close",
        "reset": "Reset",
        "select_file": "Select File",
        "select_folder": "Select Folder",
        "operation_completed": "Operation completed successfully",
        "operation_failed": "Operation failed",
        "admin_required": "Administrator privileges required",
        "confirm_action": "Are you sure?",
    },
    "ru": {
        "title": "ST3_Hide - Очистка цифровых следов",
        "version": "Версия 2.0.0",
        "dashboard": "Главная",
        "hide_files": "Скрытие файлов",
        "system_cleaner": "Очистка системы",
        "eraser": "Удаление",
        "settings": "Настройки",
        "about": "О программе",
        "start": "Начать",
        "stop": "Остановить",
        "clean": "Очистить",
        "cancel": "Отмена",
        "save": "Сохранить",
        "close": "Закрыть",
        "reset": "Сброс",
        "select_file": "Выбрать файл",
        "select_folder": "Выбрать папку",
        "operation_completed": "Операция завершена успешно",
        "operation_failed": "Операция не удалась",
        "admin_required": "Требуются права администратора",
        "confirm_action": "Вы уверены?",
    }
}

def get_text(key: str, language: str = "en") -> str:
    """Get text string for given language and key"""
    if language not in LANGUAGES:
        language = "en"
    return LANGUAGES[language].get(key, key)
