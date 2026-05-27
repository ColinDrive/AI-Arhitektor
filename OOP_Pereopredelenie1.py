class Person:
    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name

    def display_info(self):
        return f"Name: {self.name}"
    

class Employee(Person):
    def __init__(self, name, company):
        super().__init__(name)                   # вызываем конструктор родителя
        self.__company = company

    def display_info(self):                      # переопределяем метод
        base_info = super().display_info()       # вызываем оригинальный метод из Person
        return f"{base_info}\tCompany: {self.__company}"
    
tom = Employee("Tom", "GangBang")
print(tom.display_info())

# Employee наследует __init__ и name от Person.
# Мы переопределяем display_info — добавляем вывод компании.
# super().display_info() — вызываем оригинальную версию метода из Person, чтобы не дублировать код.