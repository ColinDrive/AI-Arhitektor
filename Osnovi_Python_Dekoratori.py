# Определение декоратора
def select(input_func):
    def output_func():
        print("***************")
        input_func()   # вызов оригинальной функции
        print("***************")
    return output_func

# Применение декоратора
@select
def hello():
    print("Hello brothers!")


hello()     