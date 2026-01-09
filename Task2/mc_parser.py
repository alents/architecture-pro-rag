import requests
from bs4 import BeautifulSoup
import re

STOP_HEADERS = {
    "sounds",
    "data values",
    "achievements",
    "advancements",
    "videos",
    "history",
    "issues"
    "trivia",
    "gallery",
    "references",
    "external links",
    "navigation",
    "see also"
}

def get_fandom_entity_text(url: str) -> str:
    html = requests.get(url, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")

    content = soup.find("div", class_="mw-parser-output")
    if not content:
        return ""

    # Удаляем заведомый мусор
    for tag in content.find_all([
        "table", "aside", "figure", "sup","nav"]):
        tag.decompose()

    # Удаляем ненужные span-ы
    for span in content.select('span:not(.mw-headline)'):
        span.decompose()

    parts = []
    stop = False

    for el in content.find_all(["h2", "h3", "h4", "p"], recursive=False):
        text = el.get_text().strip()
        if not text:
            continue

        if el.name in ("h2", "h3", "h4"):
            header = text.lower()
            if header in STOP_HEADERS:
                stop = True
                continue

            level = int(el.name[1])
            md_prefix = "#" * level
            parts.append(f"\n{md_prefix} {text}\n")
            continue

        if stop:
            break

        parts.append(text)

    return "\n\n".join(parts).strip()

def normalize_markdown(text: str) -> str:
    # 1. Удаляем пустые или мусорные заголовки (#, ##, ### ... с пробелами или пустые)
    # Пример: "##", "###   ", "#    "
    text = re.sub(r'^(#{1,6})\s*$', '', text, flags=re.MULTILINE)

    # 2. Удаляем лишние пустые строки подряд:
    #    - если 3+ пустых подряд → превращаем в ровно 2
    #    - двойные сохраняем, т.к. это границы абзацев
    text = re.sub(r'\n{3,}', '\n\n', text)

    # 3. Удаляем ведущие и завершающие пустые строки
    text = text.strip()

    return text

categ_list = ["mobs", "items", "blocks"]
for categ in categ_list:
    print("Processing category", categ)
    folder_name = f"knowledge_base/minecraft/original/{categ}/"
    with open(f"{folder_name}toc.txt") as file:
        articles = [row.strip() for row in file]
    for article_name in articles:
        url = f"https://minecraft.wiki/w/{article_name}"
        print(f"Processing {url}")
        text = normalize_markdown(get_fandom_entity_text(url))
        with open(f"{folder_name}{article_name}.md", "w", encoding="utf-8") as f:
            f.write(text)



