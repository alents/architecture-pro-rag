from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict

# загрузка модели
#model_name = "sentence-transformers/multi-qa-mpnet-base-dot-v1"
model_name = "BAAI/bge-base-en-v1.5"
model = SentenceTransformer(model_name)

def _generate_embeddings(
        texts: List[str],
        batch_size: int = 32,
        normalize: bool = True
) -> np.ndarray:
    """
    Получить эмбеддинги для списка текстов.
    texts: список текстов
    batch_size: размер батча
    normalize: если True, нормализовать эмбеддинг (L2)
    """
    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=normalize
    )
    return embeddings

def generate_embeddings(chunked_docs):
    # извлекаем тексты чанков
    chunk_texts = [doc["text"] for doc in chunked_docs]

    # генерируем эмбеддинги
    chunk_embeddings = _generate_embeddings(chunk_texts, batch_size=16)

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