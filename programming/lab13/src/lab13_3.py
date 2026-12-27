inverted = {}
for file, path in files.items():
    inverted.setdefault(path, []).append(file)
