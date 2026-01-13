#!/bin/bash

# Абсолютный путь к Python
PYTHON_BIN="/opt/homebrew/bin/python3"

# Абсолютный путь к скрипту переиндексации
SCRIPT_PATH="/Users/lents/Desktop/Architect_Course/Sprint7/architecture-pro-rag/Task6/update_index.py"

# Путь к лог-файлу cron
LOG_FILE="/Users/lents/Desktop/Architect_Course/Sprint7/architecture-pro-rag/Task6/cron.log"

# Команда, которую нужно добавить в crontab
CRON_JOB="0 6 * * * $PYTHON_BIN $SCRIPT_PATH >> $LOG_FILE 2>&1"

# Добавляем команду в crontab, избегая дубликатов
(crontab -l 2>/dev/null | grep -v -F "$SCRIPT_PATH" ; echo "$CRON_JOB") | crontab -
