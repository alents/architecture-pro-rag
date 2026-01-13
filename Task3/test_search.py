from chromadb import PersistentClient
from embedding_model import LocalBGEEncoder

embedder = LocalBGEEncoder()

def embed(text: str):
    return embedder.encode(text)

# -------------------------------
# 2. Подключение к существующей Chroma коллекции
# -------------------------------
client = PersistentClient(path="../chroma_store")   # тот самый каталог, который был создан ранее

collection = client.get_collection(
    name="minecraft_corpus"                      # коллекция, созданная в предыдущем процессе
)

def search(query):
    query_vector = embed(query)
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=5,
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
        print("text:", doc)


# -------------------------------
# 3. Выполнение запроса
# -------------------------------
if __name__ == "__main__":
    """
    Примеры вопросов:
    1. How are Orle Navo created and what materials are needed?
    2. How long does it take for an Orle Navo to grow to full size after being summoned?
    3. How can Raso Leso blocks be used in powering a Qumi Nami?
    """
    while True:
        q = input("Введите запрос (или 'exit' для выхода): ")
        if q.lower() == "exit":
            break
        print(search(q))
