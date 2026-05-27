def say_hi(current_name):
    new_name = "Bob"
    return f"Hello, {new_name}", new_name   # возвращаем новое значение


def say_bye(person_name):
    return f"Goodbye, {person_name}"


name = "Tom"
greeting, name = say_hi(name)   # обновляем name
print(greeting)
print(say_bye(name))