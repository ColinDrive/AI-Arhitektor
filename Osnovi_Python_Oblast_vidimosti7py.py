name = "Tom"


def say_hi():
    global name    # теперь нет конфликта с параметром
    name = "Bob"
    return f"Hello, {name}"


def say_bye():
    return f"Goodbye, {name}"


print(say_hi())      # Hello, Bob
print(say_bye()) # Goodbye, Bob ← глобальная изменилась