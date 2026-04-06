# Concepts: @staticmethod, __str__, __eq__, __lt__, __add__

from math import sqrt
from xmlrpc.client import Boolean


class Rectangle:
    """
    Represents a rectangle with a width and height.

    Instance Attributes:
        width (float): The rectangle's width.
        height (float): The rectangle's height.

    Methods to implement:
        __init__(self, width, height)
            Store width and height.
            Raise ValueError("Width and height must be positive") if either <= 0.

        area(self)
            Return width * height.

        perimeter(self)
            Return 2 * (width + height).

        is_square(self)
            Return True if width == height, False otherwise.

        @staticmethod validate(width, height)
            Return True if both width and height are > 0, False otherwise.
            Must work when called directly on the class without any instance:
                Rectangle.validate(5, 3)   # True
                Rectangle.validate(-1, 3)  # False

        @staticmethod from_area_and_ratio(area, ratio)
            Compute dimensions from a target area and width-to-height ratio:
                height = sqrt(area / ratio)
                width  = height * ratio
            Return a new Rectangle with those dimensions.
            Example: Rectangle.from_area_and_ratio(50, 2) → width≈10, height≈5

        __str__(self)
            Return a string in this exact format (use actual values):
            "Rectangle(width=5.0, height=3.0)"

        __eq__(self, other)
            Two rectangles are equal if their areas are equal.

        __lt__(self, other)
            A rectangle is less than another if its area is smaller.

        __add__(self, other)
            Return a new Rectangle where:
                new width  = self.width  + other.width
                new height = self.height + other.height
    """

    def __init__(self, width, height):
        # YOUR CODE HERE
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive")
        self.width = width
        self.height = height

    def area(self):
        # YOUR CODE HERE
        return self.height * self.width

    def perimeter(self):
        # YOUR CODE HERE
        return 2 * (self.height + self.width)

    def is_square(self):
        # YOUR CODE HERE
        if self.width == self.height:
            return True
        else:
            return False

    @staticmethod
    def validate(width, height):
        # YOUR CODE HERE
        if width > 0 and height > 0:
            return True
        else:
            return False

    @staticmethod
    def from_area_and_ratio(area, ratio):
        # YOUR CODE HERE
        height = sqrt(area / ratio)
        width = height * ratio
        return Rectangle(height,width)

    def __str__(self):
        # YOUR CODE HERE
        return f"Rectangle(width={self.width}, height={self.height})"

    def __eq__(self, other):
        # YOUR CODE HERE
        if not isinstance(self, Rectangle):
            return False

        return self.width * self.height == other.width * other.height

    def __lt__(self, other):
        # YOUR CODE HERE
        if not isinstance(self, Rectangle):
            return False
        return self.width * self.height < other.width * other.height

    def __add__(self, other):
        # YOUR CODE HERE
        new_width = self.width + other.width
        new_height = self.height + other.height
        return Rectangle(new_width,new_height)
