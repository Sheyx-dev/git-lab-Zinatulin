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
