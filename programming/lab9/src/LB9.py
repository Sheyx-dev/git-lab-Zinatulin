word = input()
polovina_word = len(word) // 2
print(word[:polovina_word])

text = input()
count_a = text.lower().count('a')
total = len(text)
percentage = (count_a / total) * 100
print(f"{percentage:.2f}")

text = input()
normal = ' '.join(text.strip().split())
print(normal)

word = input()
if len(word) == 12:
    third = 4
    part1 = word[:third]
    part2 = word[third:2*third]
    part3 = word[2*third:]
    result = part2 + part3 + part1
    print(result)


dec_str = input()
dec_num = int(dec_str)

#if dec_num == 0:
#    binary = "0"
#else:
#    binary = ""
#    while dec_num > 0:
#        binary = str(dec_num % 2) + binary
#        dec_num = dec_num // 2
#
#print(binary)
print(bin(dec_num)[2:])
