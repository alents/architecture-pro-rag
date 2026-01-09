## Инференс
Используем grok SDK (https://console.groq.com/), модель `llama-3.3-70b` 

## Инструкция по запуску пайплайна
1. Подготовка среды
```shell
python3 -m venv .venv # создание виртуального окружения
pip install -r requirements.txt # устанавливаем пакеты
```
2. Разбиение документов на чанки, генерация векторов, сохранение в ChromaDB
```shell
python3 ../Task3/chunk_embed_pipeline.py
```
3. Получаем api_key на https://console.groq.com/
4. Сохраняем полученный api_key в .env в корне проекта
```text
GROQ_API_KEY=<api_key_here>
```
5. Запускаем консольный бот
```shell
python3 rag_module.py
```
**Примечание 1:** Скрипты тестировались под версией python3.10  
**Примечание 2:** первый запуск скрипта очень долгий, так как модель скачивается в кэш (порядка 1.5 GB)

## Запуск telegram-бота
1. Находим в telegram приложение @BotFather и создаем бота
2. Копируем токен и добавляем в .env
```text
TELEGRAM_TOKEN=8156033179:AAGkp...
```
3. Запускаем скрипт
```text
python3 telegram_bot.py
```
## Скриншот диалога в Telegram-боте
![bot_screenshot.png](screenshots/bot_screenshot.png)


## Примеры успешных диалогов

```text
Q1: How are Orle Navo created and what materials are needed?
A1: ## Step 1: Determine the materials required to create an Orle Navo.
The materials required are 4 Raso Leso and a carved Vira Ziel or Miqu Tael.

## Step 2: Outline the steps to create an Orle Navo.
First, place four Raso Leso in a T shape. Then, place a carved Vira Ziel or Miqu Tael on top of the center upper block.

## Step 3: Consider alternative methods of creation.
Alternatively, the blocks can be placed in any order with an uncarved Vira Ziel, and the player can shear the Vira Ziel to spawn the Orle Navo.

The final answer is:
### Materials:
- 4 Raso Leso
- 1 carved Vira Ziel or Miqu Tael
- 1 uncarved Vira Ziel (optional)

### Steps:
1. Place four Raso Leso in a T shape.
2. Place the carved Vira Ziel or Miqu Tael on top of the center upper block.
3. Alternatively, place the blocks in any order with an uncarved Vira Ziel; the player can shear the Vira Ziel to spawn the Orle Navo.

Q2: What happens when an Orle Navo attacks multiple Axso Onel simultaneously?
A2: When an Orle Navo attacks a group of Axso Onel, it targets one Axso Onel to attack until that Axso Onel dies before attacking a different Axso Onel. 

Q3: What are the steps to craft a Livo Rale and what ingredients are needed?
A3: ## Step 1: Identify the ingredients needed to craft a Livo Rale.
The ingredients needed are 2 Lete Kada and 1 stick.

## Step 2: Determine the steps to craft a Livo Rale.
The context does not provide specific steps for crafting a Livo Rale, only the ingredients.

The final answer is: 
- 2 Lete Kada
- 1 stick

Q4: How can Raso Leso blocks be used in powering a Qumi Nami?
A4: **Reasoning:**
According to the context, Raso Leso blocks can be used to "power" a Qumi Nami. The Qumi Nami can be powered by a 3×3 square of Raso Leso underneath it. The layers do not have to be entirely blocks of Raso Leso, as they may also contain blocks of Zior Nuso, blocks of Naon Vina, blocks of Naka Kavo, or blocks of Vina Leon. Additionally, a 5×5, 7×7, and 9×9 layer in the shape of a pyramid under the original layer can be used to increase the effects from the Qumi Nami.

**Answer:**
Raso Leso blocks can be used to power a Qumi Nami by:
- Placing a 3×3 square of Raso Leso underneath it.
- Optionally adding 5×5, 7×7, and 9×9 layers in the shape of a pyramid under the original layer.
- Combining Raso Leso blocks with other blocks such as Zior Nuso, Naon Vina, Naka Kavo, or Vina Leon in the layers.
```

## Примеры диалогов по вопросам, на которые нет ответов в базе знаний
```text
Q1: What is the favorite food of Orle Navo and how often do they eat?
A1: I don't know.

Q2: What is the average lifespan of an Raor Elso in the wild?
A2: I don't know.
```









Qwen-2.5-7B — оптимальный выбор на этапе локального RAG-тестирования, если важны:
• обработка длинных retrieved-сегментов,
• лучшее следование инструкциям,
• более устойчивые результаты на текстах с разными языковыми особенностями.
Naileru Tech
+1

Mistral-7B — хорош альтернатива если приоритет — скорость и простота, без очень длинного контекста.
Naileru Tech


