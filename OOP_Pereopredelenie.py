class Person:
    def __init__(self, name):
        self.__name = name
    
    @property
    def name(self):
        return self.__name

    def do_nothing(self):
        return f"{self.name} does nothing"

class Employee(Person):
    def __init__(self, name):
        super().__init__(name)

    def work(self):
        return f"{self.name} works"

class Student(Person):
    def __init__(self, name):
        super().__init__(name)

    def study(self):
        return f"{self.name} studies"

def act(person):
    if isinstance(person, Student):
        return person.study()
    elif isinstance(person, Employee):
        return person.work()
    elif isinstance(person, Person):
        return person.do_nothing()

tom = Employee("Tom")
bob = Student("Bob")
sam = Person("Sam")

print(act(tom))
print(act(bob))
print(act(sam))
    
# Проверка типа объекта — isinstance()
# Иногда нужно узнать, к какому типу относится объект. 
# isinstance(object, Type)   
    