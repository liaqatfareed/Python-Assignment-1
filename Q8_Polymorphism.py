class Shape:

    def area(self):
        return 0

class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


def print_area(shape):
    print("Area:", shape.area())

rectangle = Rectangle(10, 5)

circle = Circle(7)

print_area(rectangle)
print_area(circle)