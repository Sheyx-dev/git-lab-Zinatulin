print("Введите размеры чемодана (a1, a2, a3) через пробел:")
a = list(map(float, input().split()))
print("Введите размеры коробки (b1, b2, b3) через пробел:")
b = list(map(float, input().split()))

if len(a) != 3 or len(b) != 3:
    print("Ошибка: нужно ввести ровно три числа для каждого предмета.")
else:
    a.sort()
    b.sort()

    can_fit = all(b[i] <= a[i] for i in range(3))

    if can_fit:
        print("Коробка помещается в чемодан — можно сэкономить на оплате.")
    else:
        print("Коробка не помещается в чемодан — сэкономить не получится.")
