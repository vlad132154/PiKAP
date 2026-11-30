from .color import Color
from .shape import Shape


class Rectangle(Shape):
    figure_name = "Прямоугольник"

    def __init__(self, width, height, color):
        if width <= 0 or height <= 0:
            raise ValueError("Размеры должны быть положительными")
        self.width = width
        self.height = height
        self.color = Color(color)

    def area(self):
        return self.width * self.height

    def __repr__(self):
        return "{}: {} × {}, цвет {}, площадь {:.2f}".format(
            self.name(), self.width, self.height, self.color.value, self.area())
