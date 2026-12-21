print ("ЗАДАЧА 1")

def calculate_a():
    return 1 - (0.6 * 0.7 * 0.8 * 0.9)


def calculate_b():
    p0 = 0.4 * 0.3 * 0.2 * 0.1

    p1 = (0.6 * 0.3 * 0.2 * 0.1 +
          0.4 * 0.7 * 0.2 * 0.1 +
          0.4 * 0.3 * 0.8 * 0.1 +
          0.4 * 0.3 * 0.2 * 0.9)

    return 1 - p0 - p1


def main():
    print("а)", round(calculate_a(), 4))
    print("б)", round(calculate_b(), 4))

main()

print ("ЗАДАЧА 2")

def a():
    return (1 / 6) ** 3


def b():
    return 6 / (6 ** 3)


def main():
    print("а) Все три кости покажут 5:", round(a(), 5))
    print("б) На всех костях одинаковое число:", round(b(), 5))

main()

print ("ЗАДАЧА 3")

def a1():
    return 3 * 5 / 216


def b1():
    return 3 * 6 * 5 / 216


def c1():
    return 6 * 5 * 4 / 216


def main():
    print("а) На 2х гранях появится одно очко, а на третьей другое - ", round(a1(), 5))
    print("б) На 2х гранях появится одинаковое кол-во очков, а на третьей другое - ", round(b1(), 5))
    print("в) На всех выпавших гранях появится разное число - ", round(c1(), 5))

main()

print ("ЗАДАЧА 4")


def calculate():
    n = 5
    p = 0.8 ** n

    return n, p


def main():
    n, p = calculate()

    print("Количество выстрелов:", n)
    print("Вероятность:", p)

main()


