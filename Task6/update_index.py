from pathlib import Path
import json
from datetime import datetime
import hashlib
import os
from indexer import index_files, reindex_files, delete_from_index, init_chroma

DOC_ROOT = Path(__file__).resolve().parents[1] / "Task2"
TARGET_ROOT = DOC_ROOT / "knowledge_base" / "minecraft" / "target"

SNAPSHOT_FILE = Path(__file__).parent / "kb_snapshot.json"
JSON_LOG_FILE = Path(__file__).parent / "update_index.log"  # JSON Lines

# --------------------------
# Сканер
# --------------------------

def get_rel_path(full_path: Path) -> str:
    """Возвращает относительный путь начиная с knowledge_base/..."""
    parts = full_path.parts
    start = parts.index("knowledge_base")
    tail = Path(*parts[start:])
    return str(tail)

def compute_file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def scan_directory(base_dir: Path) -> dict:
    result = {}
    if not base_dir.exists():
        return result
    for root, _, files in os.walk(base_dir):
        for file in files:
            full_path = Path(root) / file
            rel_path = get_rel_path(full_path)
            result[rel_path] = compute_file_hash(full_path)
    return result

def load_snapshot() -> dict:
    if not SNAPSHOT_FILE.exists():
        return {}
    with open(SNAPSHOT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_snapshot(snapshot: dict):
    with open(SNAPSHOT_FILE, "w", encoding="utf-8") as f:
        json.dump(snapshot, f, indent=2, ensure_ascii=False)

def compare_snapshots(old: dict, new: dict) -> dict:
    old_keys = set(old.keys())
    new_keys = set(new.keys())
    added = list(new_keys - old_keys)
    deleted = list(old_keys - new_keys)
    updated = [k for k in (old_keys & new_keys) if old[k] != new[k]]
    return {"added": added, "updated": updated, "deleted": deleted}

# --------------------------
# Пайплайн
# --------------------------

def main():
    log_entry = {
        "start_time": datetime.now().isoformat(),
        "end_time": None,
        "new_chunks": 0,
        "updated_chunks": 0,
        "deleted_chunks": 0,
        "index_size": 0,
        "file_errors_count": 0,
        "global_errors": [],
        "new_files_count": 0,
        "updated_files_count": 0,
        "deleted_files_count": 0
    }

    try:
        current_snapshot = scan_directory(TARGET_ROOT)
        if not current_snapshot:
            log_entry["global_errors"].append(f"База документов {TARGET_ROOT} пуста или не найдена")
            log_entry["end_time"] = datetime.now().isoformat()
            with open(JSON_LOG_FILE, "a", encoding="utf-8") as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
            return

        old_snapshot = load_snapshot()

        # Сравниваем слепки
        changes = compare_snapshots(old_snapshot, current_snapshot)

        new_files = changes["added"]
        updated_files = changes["updated"]
        deleted_files = changes["deleted"]

        log_entry["new_files_count"] = len(new_files)
        log_entry["updated_files_count"] = len(updated_files)
        log_entry["deleted_files_count"] = len(deleted_files)

        # Индексация новых файлов
        try:
            log_entry["new_chunks"] = index_files(new_files) if new_files else 0
        except Exception as e:
            log_entry["file_errors_count"] += len(new_files)
            log_entry["global_errors"].append(f"Ошибка при индексации новых файлов: {str(e)}")

        # Переиндексация обновлённых файлов
        try:
            log_entry["updated_chunks"] = reindex_files(updated_files) if updated_files else 0
        except Exception as e:
            log_entry["file_errors_count"] += len(updated_files)
            log_entry["global_errors"].append(f"Ошибка при переиндексации обновленных файлов: {str(e)}")

        # Удаление удалённых файлов
        try:
            log_entry["deleted_chunks"] = delete_from_index(deleted_files) if deleted_files else 0
        except Exception as e:
            log_entry["file_errors_count"] += len(deleted_files)
            log_entry["global_errors"].append(f"Ошибка при удалении файлов: {str(e)}")

        # Сохраняем новый слепок
        save_snapshot(current_snapshot)

        # Итоговый размер индекса
        _, collection = init_chroma()
        log_entry["index_size"] = collection.count()

    except Exception as e:
        log_entry["global_errors"].append(str(e))

    log_entry["end_time"] = datetime.now().isoformat()
    # Дописываем запись в конец файла JSON Lines
    with open(JSON_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    main()
