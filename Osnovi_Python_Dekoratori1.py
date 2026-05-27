# Получение параметров в декораторе
def check(input_func):
    def output_func(*args):
        input_func(*args)
    return output_func

@check
def print_person(name, age):
    print(f"Name: {name}   Age: {age}")

print_person("Tom", 38)