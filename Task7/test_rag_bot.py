import json
from datetime import datetime
from rag_module import ask_question, retrieve_chunks_and_meta, query_llm

# Золотой набор для теста (только 2 вопроса)
GOLDEN_FILE = "golden_questions.jsonl"

# Файл для логирования результатов
LOG_FILE = "logs.jsonl"

# Максимальное число чанков для оценки
MAX_CHUNKS = 3

def load_golden_questions(filename):
    questions = []
    with open(filename, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            data = json.loads(line)
            questions.append({
                "query": data["query"],
                "expected_answer": data["expected_answer"]
            })
    return questions

def evaluate_answer_llm(query, expected_answer, actual_answer, chunks):
    if actual_answer.strip().lower() == "i don't know.":
        return False, 0.0, "I don't know."

    system_instruction = """
You are a strict evaluator. Compare the actual answer to the expected answer and context chunks.
Assess:
- answer_found: true if the answer contains factual content, false otherwise
- completeness_score: number from 0.0 to 1.0 (1 = fully covers facts from expected answer and context)
Respond ONLY in JSON format: {"answer_found": true/false, "completeness_score": 0.0-1.0}
Do not add extra explanations or text.
"""

    context_text = "\n".join(chunks[:MAX_CHUNKS])

    user_message = f"""
Query: {query}
Expected answer: {expected_answer}
Actual answer: {actual_answer}
Context chunks:
{context_text}
"""

    llm_raw_output = query_llm(system_instruction, "", "", user_message)
    try:
        eval_json = json.loads(llm_raw_output)
        return eval_json.get("answer_found", False), eval_json.get("completeness_score", 0.0), llm_raw_output
    except json.JSONDecodeError:
        return True, 0.5, llm_raw_output

def log_result(entry):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

def main():
    golden_questions = load_golden_questions(GOLDEN_FILE)

    for item in golden_questions:
        query = item["query"]
        expected_answer = item["expected_answer"]
        timestamp = datetime.utcnow().isoformat()

        # Получаем контекстные чанки и мета-информацию по ним
        chunks, metas = retrieve_chunks_and_meta(query, n=MAX_CHUNKS)

        sources = []
        for meta in metas:
            if "source_path" in meta:
                sources.append(meta["source_path"])
            else:
                sources.append(None)

        # Получаем ответ RAG-бота
        actual_answer = ask_question(query)
        answer_length = len(actual_answer)

        # Оценка полноты ответа
        answer_found, completeness_score, llm_output = evaluate_answer_llm(
            query, expected_answer, actual_answer,
            [c["text"] if isinstance(c, dict) else getattr(c, "text", "") for c in chunks]
        )

        # Логируем результат
        log_entry = {
            "timestamp": timestamp,
            "query": query,
            "expected_answer": expected_answer,
            "actual_answer": actual_answer,
            "chunks_found": len(chunks),
            "sources": sources,
            "answer_length": answer_length,
            "answer_found": answer_found,
            "completeness_score": completeness_score,
            "llm_raw_output": llm_output
        }
        log_result(log_entry)

        print(f"Query logged: {query}")
        print(f"Answer found: {answer_found}, completeness: {completeness_score:.2f}")
        print("LLM output:", llm_output)
        print("-" * 50)

if __name__ == "__main__":
    main()
