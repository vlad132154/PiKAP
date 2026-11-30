from .rectangle import Rectangle


class Square(Rectangle):
    figure_name = "Квадрат"

    def __init__(self, side, color):
        super().__init__(side, side, color)

    def __repr__(self):
        return "{}: сторона {}, цвет {}, площадь {:.2f}".format(
            self.name(), self.width, self.color.value, self.area())
