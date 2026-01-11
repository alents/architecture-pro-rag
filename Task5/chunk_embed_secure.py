import chunking
from gen_embedings import generate_embeddings
from pathlib import Path
from chromadb import PersistentClient
from flashtext import KeywordProcessor
import time

# === Функция загрузки словаря блокировки ===
def load_blocked_keywords(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        # одна строка = одно ключевое слово/фразу
        keywords = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    kp = KeywordProcessor(case_sensitive=False)
    for kw in keywords:
        kp.add_keyword(kw)
    return kp

# === Фильтрация чанков ===
def filter_chunks(chunks, keyword_processor):
    """Удаляем все чанки, содержащие запрещенные ключевые слова"""
    filtered = []
    for chunk in chunks:
        text = chunk.get("text", "")
        if not keyword_processor.extract_keywords(text):
            filtered.append(chunk)
    return filtered

def store_to_db(collection, embeddings):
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

def get_rel_path(full_path, marker):
    parts = full_path.parts
    start = parts.index("knowledge_base")
    tail = Path(*parts[start:])
    return str(tail)

# Инициализация векторной БД
chroma_client = PersistentClient(path="../chroma_store")
collection = chroma_client.get_or_create_collection(
    name="minecraft_corpus",
    metadata={"hnsw:space": "cosine"}
)

# Загрузка словаря запрещённых слов
blocked_kp = load_blocked_keywords("blocked_keywords.txt")

start_time = time.perf_counter()

categ_list = ["mobs", "items", "blocks"]
DOC_ROOT = Path(__file__).resolve().parents[1] / "Task2"
embeddings_with_meta = []
processed_count = 0
for categ in categ_list:
    print("Processing category", categ)
    doc_folder = Path(f"{DOC_ROOT}/knowledge_base/minecraft/target/{categ}/")
    doc_paths = [get_rel_path(full_path, 'knowledge_base') for full_path in list(doc_folder.glob('*.md'))]

    chunking_docs = chunking.chunk_docs(DOC_ROOT, doc_paths, categ)

    # === фильтруем чанки по словарю блокировки ===
    filtered_docs = filter_chunks(chunking_docs, blocked_kp)

    embeddings_with_meta.append(generate_embeddings(filtered_docs))
    processed_count += len(doc_paths)

end_time = time.perf_counter()

# сохраняем вектора в БД
for item in embeddings_with_meta:
    store_to_db(collection, item)

print("Количество документов:", processed_count)
print("Количество чанков в индексе:", collection.count())
print(f"Время генерации векторов: {(end_time - start_time):.2f} секунд")
