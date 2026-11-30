from math import pi
import unittest
from .shape import Shape
from .rectangle import Rectangle
from .circle import Circle
from .square import Square


class ShapeTests(unittest.TestCase):
    def test_abstract(self):
        with self.assertRaises(TypeError):
            Shape()

    def test_rectangle(self):
        self.assertEqual(Rectangle(3, 4, "синий").area(), 12)

    def test_circle(self):
        self.assertAlmostEqual(Circle(14, "зелёный").area(), 196 * pi)

    def test_square(self):
        square = Square(14, "красный")
        self.assertIsInstance(square, Rectangle)
        self.assertEqual(square.area(), 196)
        self.assertIn("Квадрат", repr(square))
        square.color.value = "белый"
        self.assertIn("белый", repr(square))

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Circle(0, "серый")
