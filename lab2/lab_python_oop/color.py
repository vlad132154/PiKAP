class Color:
    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, text):
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Укажите цвет фигуры")
        self._value = text.strip()
