text = input()
count_a = text.lower().count('a')
total = len(text)
percentage = (count_a / total) * 100
print(f"{percentage:.2f}")
