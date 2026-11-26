# Задание 1. Область видимости
x = 20


def show():
    x = 10
    print(x)


show()
print(x)


# Задание 2. Сумма аргументов
def total(*args):
    return sum(args)


print(total(10, 11, 12))


# Задание 3. Именованные данные
def person(**kwargs):
    name = kwargs.get("name", "Гость")
    age = kwargs.get("age", 0)
    return name, age


print(person(name="Глеб", age=21))


# Задание 4. Функция как параметр
def increase(x):
    return x + 5


def apply(func, value):
    return func(value)


print(apply(increase, 3))


# Задание 5. Рекурсивный отсчёт
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)


countdown(3)