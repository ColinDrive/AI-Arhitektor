def log(input_func):
    def output_func(*args):
        print(f"Calling function: {input_func.__name__}")
        result = input_func(*args)
        print(f"Function {input_func.__name__} finished")
        return result
    return output_func

@log
def hello():
    print("Hello from AI Architect!")

@log
def add(a, b):
    return a + b

hello()
print(add(3, 5))