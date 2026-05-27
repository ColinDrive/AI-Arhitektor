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
    

emp = Employee("Alex", "manager")   

print(emp.display_info())
print(emp.work())
    
