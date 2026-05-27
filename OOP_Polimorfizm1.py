class Shape:
    def area(self):
        return 0
    
class Rectangle(Shape):
    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    def area(self):
        return f"Rectangle: {self.__width * self.__height}"
    
class Circle(Shape):
    def __init__(self, radius):
        self.__radius = radius
        
    def area(self):
        return f"Circle: {round(3.14 * self.__radius * self.__radius, 1)}" # округление до десятой при выводе площади
    
def print_area(shape):
    return shape.area()


rect = Rectangle(5, 4)
circle = Circle(3)

print(print_area(rect))
print(print_area(circle))
