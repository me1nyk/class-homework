from math import sqrt

class Rectangle:
    def __init__(self, width, height):
        if not Rectangle.validate(width, height):
            raise ValueError("Width and height must be positive")
        self.width = float(width)
        self.height = float(height)

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    @staticmethod
    def validate(width, height):
        return width > 0 and height > 0

    @staticmethod
    def from_area_and_ratio(area, ratio):
        h = sqrt(area / ratio)
        w = h * ratio
        return Rectangle(w, h)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.area() == other.area()

    def __lt__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.area() < other.area()

    def __add__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        new_width = self.width + other.width
        new_height = self.height + other.height
        return Rectangle(new_width, new_height)