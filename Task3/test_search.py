from chromadb import PersistentClient
from sentence_transformers import SentenceTransformer

# -------------------------------
# 1. Инициализация embedders
# -------------------------------
#model_name = "sentence-transformers/multi-qa-mpnet-base-dot-v1"
model_name = "BAAI/bge-base-en-v1.5"
embedder = SentenceTransformer(model_name)

def embed(text: str):
    return embedder.encode(text, normalize_embeddings=True).tolist()

# -------------------------------
# 2. Подключение к существующей Chroma коллекции
# -------------------------------
client = PersistentClient(path="chroma_store")   # тот самый каталог, который был создан ранее

collection = client.get_collection(
    name="minecraft_corpus"                      # коллекция, созданная в предыдущем процессе
)

# -------------------------------
# 3. Выполнение запроса
# -------------------------------
query = "How can a player construct an Orle Navo, and what block placements or environmental constraints prevent it from spawning?"
query_vector = embed(query)

results = collection.query(
    query_embeddings=[query_vector],
    n_results=3,
    include=["distances", "metadatas", "documents"]
)

# -------------------------------
# 4. Просмотр результата
# -------------------------------
for doc, meta, dist in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
):
    print("---")
    print("distance:", dist)
    print("source:", meta.get("source_path"))
    print("chunk:", meta.get("chunk_index"))
    print("start:", meta.get("char_start"))
    print("text:", doc[:200])
