#embedding_model.py
from typing import List
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL = "BAAI/bge-large-en-v1.5"

class LocalBGEEncoder:
    def __init__(self, model_name: str = MODEL):
        self.embedder = SentenceTransformer(model_name)

    def encode(self, text):
        embeddings = self.embedder.encode(
            text,
            normalize_embeddings=True
        )
        # Преобразуем в список списков для совместимости с Chroma
        return embeddings.tolist()

    def generate_embeddings(
            self,
            texts: List[str],
            batch_size: int = 32,
            normalize: bool = True
    ) -> np.ndarray:
        """
        Батч-генерация эмбеддингов для списка текстов.
        texts: список текстов
        batch_size: размер батча
        normalize: если True, нормализовать L2
        Возвращает np.ndarray размера (len(texts), embedding_dim)
        """
        embeddings = self.embedder.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=True,
            convert_to_numpy=True,
            normalize_embeddings=normalize
        )
        return embeddings