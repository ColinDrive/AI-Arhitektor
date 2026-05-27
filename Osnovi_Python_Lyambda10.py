is_positive = lambda numb: numb > 0

numbers = [-5, 3, 0, -2, 8, 1] # создаём список чисел
positive = list(filter(is_positive, numbers)) # это встроенная функция Python, которая берёт каждый элемент из списка
# которая берёт каждый элемент из списка и передаёт его в функцию (is_positive)

print(positive)   # [3, 8, 1]