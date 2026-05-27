def positive_age(input_func):
    def output_func(*args):
        name = args[0]
        age = args[1]
        if age < 0:
            age = 0
        input_func(name, age)
    return output_func

@positive_age
def print_person(name, age):
    print(f"Name: {name}  Age: {age}")

print_person("Tom", 25)
print_person("Bob", -1)