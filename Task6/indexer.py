from pathlib import Path
import logging
from chromadb import PersistentClient
from chunking import chunk_docs
from gen_embedings import generate_embeddings

# --------------------------
# Настройки
# --------------------------

DOC_ROOT = Path(__file__).resolve().parents[1] / "Task2"
CHROMA_DB_PATH = DOC_ROOT / "chroma_store"
COLLECTION_NAME = "minecraft_corpus"

# Логирование
logger = logging.getLogger("indexer")
logger.setLevel(logging.INFO)
handler = logging.FileHandler(Path(__file__).parent / "indexer.log", encoding="utf-8")
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

# --------------------------
# Вспомогательные функции
# --------------------------

def normalize_rel_path(rel_path: str) -> str:
    """Нормализует относительный путь к единому формату с прямыми слэшами"""
    return str(Path(rel_path).as_posix())


def get_category(rel_path: str) -> str:
    """Получает категорию файла из структуры knowledge_base/minecraft/target/<category>/file.md"""
    parts = Path(rel_path).parts
    return parts[3] if len(parts) > 3 else None


# --------------------------
# Инициализация ChromaDB
# --------------------------

def init_chroma():
    """Инициализация или подключение к коллекции ChromaDB"""
    client = PersistentClient(path=str(CHROMA_DB_PATH))
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )
    return client, collection


def store_to_db(collection, embeddings):
    """Сохраняет чанки в ChromaDB"""
    if not embeddings:
        return 0
    ids = [e["id"] for e in embeddings]
    vectors = [e["embedding"] for e in embeddings]
    metadatas = [e["metadata"] for e in embeddings]
    documents = [e["text"] for e in embeddings]

    collection.add(
        ids=ids,
        embeddings=vectors,
        metadatas=metadatas,
        documents=documents
    )
    return len(ids)


# --------------------------
# Индексация
# --------------------------

def index_files(doc_rel_paths):
    """Индексирует новые файлы"""
    if not doc_rel_paths:
        return 0

    _, collection = init_chroma()
    total_chunks = 0

    for rel_path in doc_rel_paths:
        rel_path = normalize_rel_path(rel_path)
        try:
            category = get_category(rel_path)
            chunks = chunk_docs(
                base_path=DOC_ROOT,
                doc_rel_paths=[rel_path],
                category=category
            )

            added = store_to_db(collection, generate_embeddings(chunks))
            total_chunks += added

            logger.info(
                "Indexed file %s, chunks added: %d",
                rel_path, added
            )

        except Exception as e:
            logger.error("Error indexing file %s: %s", rel_path, str(e))

    return total_chunks


def reindex_files(doc_rel_paths):
    """Переиндексация изменённых файлов"""
    if not doc_rel_paths:
        return 0

    _, collection = init_chroma()
    total_chunks = 0

    for rel_path in doc_rel_paths:
        rel_path = normalize_rel_path(rel_path)
        try:
            # Удаляем старые чанки
            collection.delete(where={"source": rel_path})

            # Проверка, удалилось ли
            after = collection.get(where={"source": rel_path}, include=["ids"])
            deleted = 0 if after["ids"] else 1

            category = get_category(rel_path)

            chunks = chunk_docs(
                base_path=DOC_ROOT,
                doc_rel_paths=[rel_path],
                category=category
            )

            added = store_to_db(collection, generate_embeddings(chunks))
            total_chunks += added

            logger.info(
                "Reindexed file %s, deleted old: %d, new chunks: %d",
                rel_path, deleted, added
            )

        except Exception as e:
            logger.error("Error reindexing file %s: %s", rel_path, str(e))

    return total_chunks


def delete_from_index(doc_rel_paths):
    """Удаляет все чанки файлов по относительным путям (упрощённый вариант)"""
    if not doc_rel_paths:
        return 0

    _, collection = init_chroma()
    total_deleted = 0

    for rel_path in doc_rel_paths:
        rel_path = normalize_rel_path(rel_path)
        try:
            # Количество записей до удаления
            count_before = collection.count()

            # Удаляем все чанки файла
            collection.delete(where={"source": rel_path})

            # Количество записей после удаления
            count_after = collection.count()

            deleted = count_before - count_after
            total_deleted += deleted

            logger.info(
                "Deleted file %s, chunks removed: %d",
                rel_path, deleted
            )

        except Exception as e:
            logger.error("Error deleting file %s: %s", rel_path, str(e))

    return total_deleted

