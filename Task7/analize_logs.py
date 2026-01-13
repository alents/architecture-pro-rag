import json
from collections import defaultdict

LOG_FILE = "logs.jsonl"
THRESHOLD = 0.7  # минимальный completeness_score для корректного ответа


def load_logs(path):
    logs = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                logs.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return logs


def analyze(logs):
    failures = []
    topic_stats = defaultdict(lambda: {"failures": 0, "total": 0})
    missing_sources = 0

    for entry in logs:
        answer_found = entry.get("answer_found", False)
        completeness = entry.get("completeness_score", 0.0)
        sources = entry.get("sources", [])

        bad = (not answer_found) or (completeness < THRESHOLD)
        if bad:
            failures.append(entry)

        if sources:
            # Каждый найденный источник считается участником ответа
            for src in sources:
                topic_stats[src]["total"] += 1
                if bad:
                    topic_stats[src]["failures"] += 1
        else:
            # Полное отсутствие источников
            missing_sources += 1

    return failures, topic_stats, missing_sources


def generate_conclusions(topic_stats, failures, missing_sources):
    poorly_covered = []
    for topic, data in topic_stats.items():
        total = data["total"]
        bad = data["failures"]
        if total == 0:
            continue
        ratio = bad / total
        if ratio >= 0.30:  # условный порог "плохо покрытых" тем
            poorly_covered.append((topic, ratio, bad, total))

    conclusions = {
        "total_failures": len(failures) + missing_sources,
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
    print("\n--- KNOWLEDGE BASE GAP REPORT ---\n")

    print(f"Пробелов выявлено: {conclusions['total_failures']}")
    print(f"Вопросов без источников: {conclusions['missing_sources']}\n")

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
    logs = load_logs(LOG_FILE)
    failures, topic_stats, missing_sources = analyze(logs)
    conclusions = generate_conclusions(topic_stats, failures, missing_sources)
    print_report(conclusions)


if __name__ == "__main__":
    main()
