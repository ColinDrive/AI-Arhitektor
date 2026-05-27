def do_opration(a, b, operation): # передача лямбды в функцию
    result = operation(a, b)
    print(f"result = {result}")

do_opration(5, 4, lambda a, b: a + b)
do_opration(5, 4, lambda a, b: a * b)    