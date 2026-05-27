class Person:
    __type = "Person"          # 1
 
    @staticmethod              # 2
    def print_type():          # 3
        return Person.__type   # 4
 
 
print(Person.print_type())            # 5
 
tom = Person()
print(tom.print_type())