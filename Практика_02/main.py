def revenue_per_ticket(revenue, tickets):
    if tickets == 0:
        return "На ноль делить нельзя"
    return revenue / tickets


assert revenue_per_ticket(4800, 8) == 600.0
assert revenue_per_ticket(4800, 0) == "На ноль делить нельзя"
assert revenue_per_ticket(1500, 5) == 300.0

words = ["код", "файл", "программа"]
sorted_words = sorted(words, key=lambda word: len(word))
print(sorted_words)