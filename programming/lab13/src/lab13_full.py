#1 задание
files = {
    "1.bmp": "C:/Users/User/Cool_Pictures",
    "2.docx":   "C:/Users/User/Рефераты",
    "3.pptx":     "C:/Projects/История",
    "4.txt":   "D:/Unsorted/Important",
    "5.xlsx":   "C:/Program Files/Installer",
    "6.pdf":   "C:/Users/User/Важно",
    "67.gif":   "D:/Unsorted/Unimportant",
}

#2 задание
keys = list(files.keys())
print("Список всех ключей:", keys)
print()

print("Пары ключ-значение:")
for key in keys:
    print(f"{key} -> {files[key]}")
print()

query = input("Введите имя файла для поиска: ")
if query in files:
    print(f"Файл найден. Путь: {files[query]}")
else:
    print("Такого файла в словаре нет")

#3 задание
inverted = {}
for file, path in files.items():
    inverted.setdefault(path, []).append(file)

print()
print("Перевёрнутый словарь:")
for path, file_list in inverted.items():
    print(f"{path} -> {file_list}")

