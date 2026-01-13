#gen_embedings.py
from typing import List, Dict
from embedding_model import LocalBGEEncoder

encoder = LocalBGEEncoder()

def generate_embeddings(chunked_docs):
    # извлекаем тексты чанков
    chunk_texts = [doc["text"] for doc in chunked_docs]

    # генерируем эмбеддинги
    chunk_embeddings = encoder.generate_embeddings(chunk_texts, batch_size=16)

    # проверим размерность
    print(chunk_embeddings.shape)  # ожидаем (N, 768)

    embeddings_with_metadata: List[Dict] = []

    for i, doc in enumerate(chunked_docs):
        emb_vector = chunk_embeddings[i].tolist()  # Chroma ожидает обычные списки
        embeddings_with_metadata.append({
            "id": doc["id"],
            "embedding": emb_vector,
            "metadata": doc["metadata"],
            "text": doc["text"]
        })

    return embeddings_with_metadata

__all__ = ['generate_embeddings']