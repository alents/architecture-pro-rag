#chunk_embed_pipeline.py
import chunking
from gen_embedings import generate_embeddings
from pathlib import Path
from chromadb import PersistentClient
import time


def store_to_db(collection, embeddings):
    # готовим данные для сохранения
    ids = [e["id"] for e in embeddings]
    vectors = [e["embedding"] for e in embeddings]
    metadatas = [e["metadata"] for e in embeddings]
    documents = [e["text"] for e in embeddings]

    # сохраняем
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

    #print([(item['id'], item['metadata']['start_index'], item['metadata']['end_index']) for item in chunking_docs])

    embeddings_with_meta.append(generate_embeddings(chunking_docs))
    processed_count += len(doc_paths)

end_time = time.perf_counter()

# сохраняем вектора в БД
for item in embeddings_with_meta:
    store_to_db(collection, item)

print("Количество документов:", processed_count)

print("Количество чанков в индексе:", collection.count())

print(f"Время генерации векторов: {(end_time - start_time):.2f} секунд")



