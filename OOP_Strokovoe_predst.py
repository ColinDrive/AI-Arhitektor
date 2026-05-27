# Пример с переопределением __str__()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        return self                    # вызовет __str__

    def __str__(self):
        return f"Name: {self.name}  Age: {self.age}"


tom = Person("Tom", 23)
print(tom)                                # Name: Tom  Age: 23
print(tom.display_info())                 # Name: Tom  Age: 23


# Когда Python видит print(tom) или str(tom), он автоматически вызывает метод __str__() объекта.