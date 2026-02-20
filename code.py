# вычисление функции F(x) по условию

x1 = 0
x2 = 6
dx = 1

a = 1
b = 2
c = 0.5

x = x1

while x <= x2:

    # проверяем первое условие
    if b > 0 and x > 1:
        F = x**2 / b

    # второе условие
    elif c != 0:
        F = a * x + b / c

    # иначе
    else:
        F = a - b * x

    print("x =", x, "F =", F)

    x += dx
