from abc import ABC, abstractmethod


class Shape(ABC):
    @classmethod
    def name(cls):
        return cls.figure_name

    @abstractmethod
    def area(self):
        """Вернуть площадь фигуры."""
