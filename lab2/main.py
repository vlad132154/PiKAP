from tabulate import tabulate
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


def main():
    n = 14
    shapes = [Rectangle(n, n, "синий"), Circle(n, "зелёный"),
              Square(n, "красный")]
    rows = [(i, repr(shape)) for i, shape in enumerate(shapes, 1)]
    print(tabulate(rows, headers=["№", "Фигура, размеры и площадь"]))


if __name__ == "__main__":
    main()
