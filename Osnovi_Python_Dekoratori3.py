# Модификация результата функции
def check(input_func):
    def output_func(*args):
        result = input_func(*args)
        if result < 0:
            result = 0
        return result
    return output_func

@check
def sum(a, b):
    return a + b

print(sum(10, 20))
print(sum(10, -20))