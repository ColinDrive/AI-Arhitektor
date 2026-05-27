class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_greeting(self):
        return f"Hello, my name {self.name}"
    
    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}"
    

tom = Person("Tom", 20)
bob = Person("Bob", 30)
print(tom.get_greeting())
print(bob.get_greeting())
print(tom.get_info())
print(bob.get_info())
greeting = tom.get_greeting()
