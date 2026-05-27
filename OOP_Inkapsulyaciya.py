class Person:
    def __init__(self, name):
        self.__name = name
        self.__age = 1

    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, age):
        if 1 < age < 100:
            self.__age = age
        else:
            print("Warning!")

    @property
    def name(self):
        return self.__name
    
    @name.setter # Это декоратор. Он говорит Python: «Следующий метод name будет сеттером для свойства name».
    def name(self, new_name): # специально назвали параметр new_name, а не name, чтобы не путаться с самим свойством name
        if isinstance(new_name, str) and len(new_name.strip()) > 0: # проверяет, является ли new_name строкой (str), убираем пробелы в начале и конце строки, проверяет, что после удаления пробелов строка не пустая.
            self.__name = new_name
        else:
            print("Warning! Name must be a non-empty string!")

    def display_info(self):
        return f"Name: {self.__name}\tAge: {self.__age}"
    
tom = Person("Tom")
print(tom.display_info())

tom.name = "Spider-man"
tom.name = ""
tom.name = "   "
tom.name = 123
tom.age = 25
tom.age = -50
print(tom.display_info())    