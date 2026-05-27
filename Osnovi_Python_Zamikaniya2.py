def make_power(exponent):
    def new_make(base):
        return base ** exponent
    return new_make


square = make_power(2)
cube = make_power(3)

print(square(5))
print(cube(2))
print(square(3))