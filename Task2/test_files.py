import os, glob


base_folder = "knowledge_base/minecraft/original/blocks"

# Получаем список всех элементов
all_files = os.listdir(base_folder)

md_files = glob.glob(os.path.join(base_folder, '*.md'))

# Фильтруем, чтобы оставить только файлы
#files_only = [item for item in all_items if os.path.isfile(os.path.join(folder_path, item))]

print(md_files)