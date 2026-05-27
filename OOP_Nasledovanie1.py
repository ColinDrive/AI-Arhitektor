class Person:
    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name
    
    def display_info(self):
        return f"Name: {self.name}"
    
class Employee(Person):
    def __init__(self, name, post):
        super().__init__(name)
        self.__post = post

    @property
    def post(self):
        return self.__post

    def work(self):
        return f"{self.name} is working on project in post {self.post}"
    

class Developer(Employee):
    def __init__(self, name, post, programming_language):
        super().__init__(name, post)
        self.__programming_language = programming_language

    @property
    def programming_language(self):
        return self.__programming_language
    
    def code(self):
        return f"{self.name} is coding in {self.programming_language} as {self.post}"
    

xyz = Developer("Alex", "God", "Python")

print(xyz.code())
print(xyz.work())
print(xyz.name)
print(xyz.post)
