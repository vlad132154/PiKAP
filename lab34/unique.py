"""Задача 3. Ленивый итератор без повторений."""


class Unique:
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.pop("ignore_case", False)
        if kwargs:
            raise TypeError("Неизвестные именованные параметры")
        if not isinstance(self.ignore_case, bool):
            raise TypeError("ignore_case должен быть bool")
        self._items = iter(items)
        self._seen = []

    def __iter__(self):
        return self

    def __next__(self):
        for item in self._items:
            key = (item.casefold() if self.ignore_case
                   and isinstance(item, str) else item)
            if key not in self._seen:
                self._seen.append(key)
                return item
        raise StopIteration


if __name__ == "__main__":
    data = ["a", "A", "b", "B", "a", "A", "b", "B"]
    print("С учётом регистра:", list(Unique(data)))
    print("Без учёта регистра:", list(Unique(data, ignore_case=True)))
    print("Генератор:", list(Unique(x % 3 for x in range(10))))
    print("Списки:", list(Unique([[1], [1], [2]])))
