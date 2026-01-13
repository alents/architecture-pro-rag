# rag_module.py
from chromadb import PersistentClient
from embedding_model import LocalBGEEncoder
from groq import Groq
from dotenv import load_dotenv
import logging

logging.basicConfig(
    filename="rag_module.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
)
logger = logging.getLogger("rag_module")

load_dotenv()

# === Настройка Chroma и Groq ===
client = PersistentClient(path="../chroma_store")
collection = client.get_collection(name="minecraft_corpus")
encoder = LocalBGEEncoder()

def retrieve_chunks(query, n=5):
    query_vector = encoder.encode(query)
    results = collection.query(query_embeddings=[query_vector], n_results=n)
    chunks_with_meta = []
    for text, meta in zip(results['documents'][0], results['metadatas'][0]):
        source_info = (
            f"(source_name: {meta.get('source_name','unknown')}, "
            f"path: {meta.get('source_path','-')}, "
            f"category: {meta.get('source_category','-')}, "
            f"chunk_index: {meta.get('chunk_index','-')}, "
            f"start: {meta.get('start_index','-')}, "
            f"end: {meta.get('end_index','-')})"
        )
        chunks_with_meta.append(f"{text} {source_info}")
    return chunks_with_meta

def retrieve_chunks_and_meta(query, n=5):
    query_vector = encoder.encode(query)
    results = collection.query(query_embeddings=[query_vector], n_results=n)
    chunks = []
    metas = []
    for text, meta in zip(results['documents'][0], results['metadatas'][0]):
        source_info = (
            f"(source_name: {meta.get('source_name','unknown')}, "
            f"path: {meta.get('source_path','-')}, "
            f"category: {meta.get('source_category','-')}, "
            f"chunk_index: {meta.get('chunk_index','-')}, "
            f"start: {meta.get('start_index','-')}, "
            f"end: {meta.get('end_index','-')})"
        )
        chunks.append(text)
        metas.append(meta)
    return chunks, metas


def build_user_message(query, chunks):
    context_text = "\n".join([f"{i+1}. {chunk}" for i, chunk in enumerate(chunks)])
    return f"Context:\n{context_text}\n\nQuestion:\n{query}"

def query_llm(system_instruction, few_shot_instruction, chain_of_thought, user_message):
    client = Groq()
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[# type: ignore
            {"role": "system", "content": system_instruction},
            {"role": "system", "content": few_shot_instruction},
            {"role": "system", "content": chain_of_thought},
            {"role": "user", "content": user_message}
        ],
        temperature=0.1,
        max_tokens=1024,
    )
    return completion.choices[0].message.content

def ask_question(user_query: str) -> str:
    chunks = retrieve_chunks(user_query, n=5)
    user_message = build_user_message(user_query, chunks)

    system_instruction = """
You are a strict, factual assistant. Follow these rules:
1. Answer only what is asked, using information from the context.
2. Do not use pretraining knowledge, common sense, or assumptions.
3. Be concise and structured. List materials or steps clearly if relevant.
4. Do not repeat information.
5. Do not add explanations, reasoning, or commentary.
6. If the context does not contain the answer, reply: "I don't know."
7. Keep answers literal and short.
    """

    few_shot_instruction = """
## Few-shot examples
**Q1:** What materials are required to craft a Livo Rale?
**A1:**
- 2 Lete Kada
- 1 stick

**Q2:** How are Orle Navo created? List the steps and required materials.
**A2:**
**Materials:**
- 4 Raso Leso
- 1 carved Vira Ziel or Miqu Tael
- 1 uncarved Vira Ziel (optional)

**Steps:**
1. Place four Raso Leso in a T shape.
2. Place the carved Vira Ziel or Miqu Tael on top of the center upper block. Must be placed last.
3. Alternatively, place the blocks in any order with an uncarved Vira Ziel; shear it to spawn the Orle Navo.
4. Ensure the four empty spaces above and below each arm of the T are air blocks. Non-air blocks prevent spawning.
5. The arrangement can be upright, lying down, or upside-down.
"""

    chain_of_thought = """
Chain-of-Thought Instructions:
- Before giving the final answer, reason step by step using only the context.
- Clearly separate your reasoning from the final answer.
- The reasoning should only involve facts from the context.
- After reasoning, provide the final answer in concise, structured form.
- If the context does not contain sufficient information to answer the question, do not invent an answer. Write "I don't know."
    """

    return query_llm(system_instruction, few_shot_instruction, chain_of_thought, user_message)

# автономный запуск
if __name__ == "__main__":
    """
    Примеры вопросов:
    1. How are Orle Navo created and what materials are needed?
    2. How long does it take for an Orle Navo to grow to full size after being summoned?
    3. How can Raso Leso blocks be used in powering a Qumi Nami?
    """
    while True:
        q = input("Введите вопрос (или 'exit' для выхода): ")
        if q.lower() == "exit":
            break
        answer = ask_question(q)
        print(answer)
        logger.info(f"Question: {q}")
        logger.info(f"Answer: {answer}")
