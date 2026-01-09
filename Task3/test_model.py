from sentence_transformers import SentenceTransformer

model_name = "BAAI/bge-large-en-v1.5"
model = SentenceTransformer(model_name)

emb = model.encode("Test sentence", normalize_embeddings=True)
print(emb.shape)
