class Polygon:
    def __init__(self, name):
        self.name = name

    def calculate_area(self):
        return 0

class Rectangle(Polygon):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
        self.name = "Square"

# Usage
rect = Rectangle(10, 5)
sq = Square(4)

print(f"{rect.name} area: {rect.calculate_area()}")
print(f"{sq.name} area: {sq.calculate_area()}")