import json
from collections import defaultdict

LOG_FILE = "logs.jsonl"
GOLDEN_FILE = "golden_questions.jsonl"
THRESHOLD = 0.7  # минимальный completeness_score для корректного ответа


def load_jsonl(path):
    data = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                data.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return data


def build_golden_dict(golden_list):
    """
    Создаём словарь: query -> expected_in_db (True/False)
    """
    golden_dict = {}
    for item in golden_list:
        expected_in_db = item.get("expected_in_db", True)
        query = item["query"]
        golden_dict[query] = expected_in_db
    return golden_dict


def analyze(logs, golden_dict):
    failures = []
    topic_stats = defaultdict(lambda: {"failures": 0, "total": 0})
    missing_sources = 0
    negative_test_errors = 0

    for entry in logs:
        query = entry.get("query")
        answer_found = entry.get("answer_found", False)
        completeness = entry.get("completeness_score", 0.0)
        sources = entry.get("sources", [])
        expected_in_db = golden_dict.get(query, True)  # по умолчанию True

        if expected_in_db:
            # Вопрос должен быть покрыт базой
            bad = (not answer_found) or (completeness < THRESHOLD)
            if bad:
                failures.append(entry)
            if sources:
                for src in sources:
                    topic_stats[src]["total"] += 1
                    if bad:
                        topic_stats[src]["failures"] += 1
            else:
                missing_sources += 1
        else:
            # Negative test: ответа быть не должно
            if answer_found and completeness > 0:
                negative_test_errors += 1
                failures.append(entry)
            # источники игнорируем
            continue

    return failures, topic_stats, missing_sources, negative_test_errors


def generate_conclusions(topic_stats, failures, missing_sources, negative_test_errors):
    poorly_covered = []
    for topic, data in topic_stats.items():
        total = data["total"]
        bad = data["failures"]
        if total == 0:
            continue
        ratio = bad / total
        if ratio >= 0.30:  # порог для "плохо покрытых тем"
            poorly_covered.append((topic, ratio, bad, total))

    conclusions = {
        "total_failures": len(failures) + missing_sources,
        "negative_test_errors": negative_test_errors,
        "poorly_covered_topics": [
            {
                "topic": t[0],
                "failure_rate": round(t[1], 2),
                "failures": t[2],
                "total": t[3]
            }
            for t in sorted(poorly_covered, key=lambda x: x[1], reverse=True)
        ],
        "missing_sources": missing_sources,
        "recommendations": [
            "Перепроверить документы и сущности, которые чаще всего приводят к ошибкам.",
            "Увеличить качество и детализацию разметки или плотность чанков для слабых тем.",
            "Проверить корректность маппинга псевдонимов, если база знаний анонимизирована.",
            "Пересмотреть подход к формированию вопросов: выявить неоднозначные или плохо формализованные запросы.",
            "Дополнить базы знаний разделами, по которым выявлены повторяющиеся пробелы."
        ]
    }

    return conclusions


def print_report(conclusions):
    print("\n--- KNOWLEDGE BASE REPORT ---\n")

    print(f"Пробелов выявлено: {conclusions['total_failures']}")
    print(f"Вопросов без источников: {conclusions['missing_sources']}")
    print(f"Ошибок на negative tests: {conclusions['negative_test_errors']}\n")

    print("Плохо покрытые темы:")
    if not conclusions["poorly_covered_topics"]:
        print("  Нет тем, превышающих порог ошибок.")
    else:
        for t in conclusions["poorly_covered_topics"]:
            print(
                f"  {t['topic']}: {t['failures']}/{t['total']} "
                f"({t['failure_rate'] * 100:.0f}% ошибок)"
            )

    print("\nРекомендации:")
    for r in conclusions["recommendations"]:
        print(f"  - {r}")

    print("\n--- END OF REPORT ---\n")


def main():
    logs = load_jsonl(LOG_FILE)
    golden_list = load_jsonl(GOLDEN_FILE)
    golden_dict = build_golden_dict(golden_list)

    failures, topic_stats, missing_sources, negative_test_errors = analyze(logs, golden_dict)
    conclusions = generate_conclusions(topic_stats, failures, missing_sources, negative_test_errors)
    print_report(conclusions)


if __name__ == "__main__":
    main()
