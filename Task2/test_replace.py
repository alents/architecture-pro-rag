import spacy, json

nlp = spacy.load("ru_core_news_lg")

def find_spans_for_entity(text, lemma_sequences, replace_mode, entity_id):
    doc = nlp(text)

    tokens = [
        {
            "text": t.text,
            "lemma": t.lemma_.lower(),
            "start": t.idx,
            "end": t.idx + len(t.text),
            "is_capitalized": t.text[0].isupper()
        }
        for t in doc
        if not t.is_space
    ]
    print(tokens)
    candidates = []

    for target_lemmas in lemma_sequences:
        n = len(target_lemmas)

        for i in range(len(tokens) - n + 1):
            window = tokens[i:i + n]
            window_lemmas = [t["lemma"] for t in window]

            if window_lemmas != target_lemmas:
                continue

            # === apply replace rules ===
            if replace_mode == "capitalized only":
                if not window[0]["is_capitalized"]:
                    continue
            elif replace_mode == "all forms / capitalized only":
                if n == 1 and not window[0]["is_capitalized"]:
                    continue
            elif replace_mode == "only capitalized forms":
                if not all(t["is_capitalized"] for t in window):
                    continue

            candidates.append({
                "entity_id": entity_id,
                "start": window[0]["start"],
                "end": window[-1]["end"],
                "length": n
            })

    return candidates

def collect_spans(text, entities):
    """
    entities = {
        "PERSON_A02": {
            "lemma_sequences": [...],
            "replace": "all forms / capitalized only"
        },
        ...
    }
    """

    all_candidates = []

    for entity_id, entity in entities.items():
        spans = find_spans_for_entity(
            text=text,
            lemma_sequences=entity["lemma_sequences"],
            replace_mode=entity["replace"],
            entity_id=entity_id
        )
        all_candidates.extend(spans)

    if not all_candidates:
        return []

    # 1) сортировка: start ↑, length ↓
    all_candidates.sort(key=lambda s: (s["start"], -s["length"]))

    # 2) удаление пересечений
    resolved = []
    current_end = -1

    for span in all_candidates:
        if span["start"] >= current_end:
            resolved.append(span)
            current_end = span["end"]

    return resolved

def replace_spans(text, spans):
    # обязательно справа налево
    spans = sorted(spans, key=lambda s: s["start"], reverse=True)

    for span in spans:
        text = (
                text[:span["start"]] +
                span["entity_id"] +
                text[span["end"]:]
        )

    return text

json_ent_text = """
{
  "ORG_R02": {
    "surface": "Новая Республика",
    "lemma_sequences": [
      ["новый", "республика"]
    ],
    "type": "ORG",
    "replace": "capitalized only"
  }
}
"""
entities = json.loads(json_ent_text)
text = """
оставил флот Новой Республики
"""
spans = collect_spans(text, entities)
print(spans)
new_text = replace_spans(text, spans)
print(new_text)