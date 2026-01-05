import spacy

nlp = spacy.load("ru_core_news_lg")

def find_spans(text):
    doc = nlp(text)

    tokens = [
        {
            "text": t.text,
            "lemma": t.lemma_,
            "start": t.idx,
            "end": t.idx + len(t.text)
        }
        for t in doc
        if not t.is_space
    ]
    print(tokens)

find_spans("на поиски Лора Сан Текки")