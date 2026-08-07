# ST3_Hide API Documentation

## Модули

### src.core.file_operations

```python
from src.core.file_operations import FileOperations

# Скрытие файла с атрибутами
success, message = FileOperations.hide_file_attributes("/path/to/file")

# Глубокое скрытие
success, message = FileOperations.hide_file_deep("/path/to/file", "new_name")

# Криптографическое скрытие
success, message = FileOperations.hide_file_crypto("/path/to/file")

# Восстановление
success, message = FileOperations.unhide_file_crypto(encrypted_path, restore_path)
```

### src.core.registry_cleaner

```python
from src.core.registry_cleaner import RegistryCleaner

# Очистка недавних документов
success, count = RegistryCleaner.clean_recent_docs()

# Очистка RunMRU
success, count = RegistryCleaner.clean_run_mru()

# Очистка UserAssist
success, count = RegistryCleaner.clean_user_assist()

# Очистка записей о удаленных программах
success, count = RegistryCleaner.clean_uninstall_entries()
```

### src.core.temp_cleaner

```python
from src.core.temp_cleaner import TempCleaner

# Очистка временных файлов Windows
success, files_deleted, size_freed = TempCleaner.clean_windows_temp()

# Очистка Prefetch
success, files_deleted, size_freed = TempCleaner.clean_prefetch()

# Пустить корзину
success, message = TempCleaner.empty_recycle_bin()

# Очистка кеша обновлений
success, files_deleted, size_freed = TempCleaner.clean_windows_update_cache()
```

### src.core.browser_cleaner

```python
from src.core.browser_cleaner import BrowserCleaner

# Очистить браузер
success, files_deleted, size_freed = BrowserCleaner.clean_browser("Chrome")

# Очистить все браузеры
success, results = BrowserCleaner.clean_all_browsers()
# results: {"Chrome": (files, size), "Firefox": (files, size), ...}
```

### src.core.logs_cleaner

```python
from src.core.logs_cleaner import LogsCleaner

# Очистить Event Logs
success, logs_cleared = LogsCleaner.clear_event_logs()

# Очистить логи антивирусов
success, files_deleted = LogsCleaner.clean_antivirus_logs()

# Очистить логи anticheat
success, files_deleted = LogsCleaner.clean_anticheat_logs()
```

### src.core.file_eraser

```python
from src.core.file_eraser import FileEraser

# Стереть файл нулями
success, message = FileEraser.erase_with_zeros("/path/to/file")

# Метод Гутмана
success, message = FileEraser.erase_gutmann("/path/to/file", progress_callback)

# Случайные данные
success, message = FileEraser.erase_random("/path/to/file")

# Стереть папку
success, files_erased, message = FileEraser.erase_directory("/path/to/dir", "zeros")
```

### src.utils.logger

```python
from src.utils.logger import setup_logger, get_logger

# Инициализировать логгер
logger = setup_logger("MyApp", logging.INFO)

# Получить существующий логгер
logger = get_logger("MyApp")

logger.info("Информационное сообщение")
logger.warning("Предупреждение")
logger.error("Ошибка", exc_info=True)
```

### src.utils.helpers

```python
from src.utils.helpers import (
    format_size,
    safe_remove,
    get_directory_size,
    file_exists,
    get_file_count
)

# Форматирование размера
formatted = format_size(1024000)  # "999.02 KB"

# Безопасное удаление
success = safe_remove("/path/to/file")

# Размер папки в байтах
size = get_directory_size("/path/to/dir")

# Проверка существования
exists = file_exists("/path/to/file")

# Количество файлов
count = get_file_count("/path/to/dir")
```

### src.utils.validators

```python
from src.utils.validators import (
    is_valid_path,
    is_valid_file,
    is_valid_directory,
    is_system_path
)

# Проверить путь
valid = is_valid_path("/path/to/item")

# Это файл?
is_file = is_valid_file("/path/to/file")

# Это папка?
is_dir = is_valid_directory("/path/to/dir")

# Это системный путь?
is_system = is_system_path("/path/to/item")
```

### src.config.settings

```python
from src.config.settings import load_config, save_config, get_setting, set_setting

# Загрузить конфигурацию
config = load_config()

# Сохранить конфигурацию
save_config(config)

# Получить отдельный параметр
value = get_setting("language", "en")

# Установить отдельный параметр
set_setting("language", "ru")
```

### src.config.language

```python
from src.config.language import get_text

# Получить текст на языке
text = get_text("hello", "en")
text_ru = get_text("hello", "ru")
```

## Примеры использования

### Пример 1: Скрыть файл и очистить систему

```python
from src.core.file_operations import FileOperations
from src.core.temp_cleaner import TempCleaner
from src.core.browser_cleaner import BrowserCleaner

# Скрыть файл
success, msg = FileOperations.hide_file_crypto("/path/to/secret.txt")
if success:
    print(f"Success: {msg}")

# Очистить систему
success, files, size = TempCleaner.clean_windows_temp()
print(f"Cleaned {files} files, freed {size} bytes")

# Очистить браузер
success, results = BrowserCleaner.clean_all_browsers()
for browser, (files, size) in results.items():
    print(f"{browser}: {files} files, {size} bytes")
```

### Пример 2: Безвозвратно удалить файл

```python
from src.core.file_eraser import FileEraser

def progress_callback(percentage):
    print(f"Progress: {percentage}%")

# Использовать метод Гутмана
success, msg = FileEraser.erase_gutmann(
    "/path/to/sensitive.txt",
    progress_callback
)

if success:
    print("File securely erased")
else:
    print(f"Error: {msg}")
```

### Пример 3: Логирование операций

```python
from src.utils.logger import setup_logger
import logging

logger = setup_logger("MyScript", logging.DEBUG)

try:
    # Ваш код здесь
    logger.info("Operation started")
    # ...
    logger.info("Operation completed")
except Exception as e:
    logger.error(f"Operation failed: {e}", exc_info=True)
```

## Обработка ошибок

Все функции возвращают кортеж (success, message) или (success, data, message):

```python
success, message = some_operation()

if success:
    print(f"Success: {message}")
else:
    print(f"Error: {message}")
    logger.error(message)
```

## Расширенное использование

### Пользовательский работник в отдельном потоке

```python
from PyQt6.QtCore import QThread, pyqtSignal
from src.core.file_eraser import FileEraser

class CustomWorker(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal(bool)
    
    def run(self):
        success, msg = FileEraser.erase_random("/path/to/file", self.progress.emit)
        self.finished.emit(success)

# Использование
worker = CustomWorker()
worker.finished.connect(on_complete)
worker.start()
```

## Лицензия

MIT License

## Поддержка

- GitHub: https://github.com/mishkanedohackers/ST3_Hide
- Discord: https://discord.gg/nQWYYT4frU
