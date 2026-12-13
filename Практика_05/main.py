class Counter:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def add(self, amount):
        self.value += amount
        return self.value


a = Counter("Первый", 14)
b = Counter("Второй", 11)

print(a.label, a.value)
print(b.label, b.value)

print(a.add(2))

print(a.value, b.value)