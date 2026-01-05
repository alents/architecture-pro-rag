import json
import random

# Слоги для генерации читаемых имен
syllables = [
    "ka", "el", "or", "vi", "na", "ra", "so", "li", "te",
    "vo", "ax", "nu", "zi", "le", "on", "mi", "qu", "da",
    "po", "ri", "ta"
]

def make_syllables(n, rng):
    """Создаёт читаемое имя из n слогов."""
    return ''.join(rng.choice(syllables) for _ in range(n)).capitalize()

def generate_fake_name(entity_id):
    """Генерация детерминированного читаемого имени без категориальных якорей."""
    rng = random.Random(entity_id)
    return f"{make_syllables(2, rng)} {make_syllables(2, rng)}"

def generate_replacements(data):
    """Генерация replacement для всех сущностей."""
    for category in data:
        for entity in data[category]:
            entity["replacement"] = generate_fake_name(entity["entity_id"])

if __name__ == "__main__":
    base_folder = "knowledge_base/minecraft/"
    with open(f"{base_folder}entities.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    generate_replacements(data)

    with open(f"{base_folder}entities_map.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("entities_map.json успешно сгенерирован.")
