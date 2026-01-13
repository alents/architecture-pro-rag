import json
import re
import os
import glob

def expand_english_forms(entity):
    """
    Возвращает список всех форм сущности для поиска:
    canonical, aliases, possessive 's-forms.
    """
    forms = [entity["canonical"]] + entity.get("aliases", [])
    # добавляем формы с 's (possessive)
    possessive_forms = [f"{f}'s" for f in forms]
    return forms + possessive_forms

def build_term_replacement_list(registry):
    """
    Формирует список кортежей (term, replacement) для всех сущностей
    и сортирует по длине терма убыванию (длинные впереди).
    """
    term_replacement_list = []
    for category_entities in registry.values():
        for entity in category_entities:
            replacement = entity["replacement"]
            terms = expand_english_forms(entity)
            for term in terms:
                term_replacement_list.append((term, replacement))
    # сортировка по длине терма, длинные впереди
    term_replacement_list.sort(key=lambda x: len(x[0]), reverse=True)
    return term_replacement_list

def replace_entities(text, registry):
    """
    Заменяет все термины всех сущностей на их replacement.
    Длинные формы заменяются первыми.
    """
    term_replacement_list = build_term_replacement_list(registry)
    for term, replacement in term_replacement_list:
        regex = rf"\b{re.escape(term)}\b"
        text = re.sub(regex, replacement, text, flags=re.IGNORECASE)
    return text

if __name__ == "__main__":
    base_folder = "knowledge_base/minecraft/"
    target_folder = os.path.join(base_folder, 'target')
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    categ_list = ["mobs", "items", "blocks"]
    # читаем JSON с mapping
    with open(os.path.join(base_folder, "entities_map.json"), "r", encoding="utf-8") as f:
        registry = json.load(f)

    # обрабатываем документы внутри категорий
    for categ in categ_list:
        print('Обработка категории', categ)
        target_categ_folder = os.path.join(target_folder, categ)
        if not os.path.exists(target_categ_folder):
            os.makedirs(target_categ_folder)

        doc_files = glob.glob(os.path.join(base_folder, 'original', categ, '*.md'))
        for doc_file in doc_files:
            print('Обработка документа ', doc_file)
            with open(doc_file, "r", encoding="utf-8") as f:
                text = f.read()
                result = replace_entities(text, registry)

            file_name = os.path.basename(doc_file)
            file_name = replace_entities(file_name, registry)

            with open(os.path.join(target_categ_folder, file_name), "w", encoding="utf-8") as f:
                f.write(result)

    print("Замена сущностей в документах завершена.")
