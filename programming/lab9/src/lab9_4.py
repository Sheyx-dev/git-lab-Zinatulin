word = input()
if len(word) == 12:
    third = 4
    part1 = word[:third]
    part2 = word[third:2*third]
    part3 = word[2*third:]
    result = part2 + part3 + part1
    print(result)
