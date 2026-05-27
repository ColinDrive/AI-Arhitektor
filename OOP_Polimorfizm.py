class Animal:
    def speak(self):
        return "Some sound"
    
class Dog(Animal):
    def speak(self):
        return "Woof!"
    
class Cat(Animal):
    def speak(self):
        return "Meow!"
    
def make_animal_speak(animal):
    return animal.speak()

dog = Dog()
cat = Cat()
animall = Animal()

print(make_animal_speak(dog))
print(make_animal_speak(cat))
print(make_animal_speak(animall))