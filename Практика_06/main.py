class Employee:
    def __init__(self, name):
        self.name = name

    def work(self):
        return "Общее действие"


class Teacher(Employee):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def work(self):
        return "Объясняет тему"


class Cook(Employee):
    def work(self):
        return "Готовит обед"


first = Teacher("Анна 2", "Python")
second = Cook("Иван 2")

for employee in [first, second]:
    print(employee.name, employee.work())

print(first.subject)