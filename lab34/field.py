"""Задача 1. Генератор значений полей словаря."""


def field(items, *args):
    assert args, "Укажите хотя бы одно поле"
    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
        else:
            selected = {key: item[key] for key in args
                        if item.get(key) is not None}
            if selected:
                yield selected


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "color": "black"},
        {"title": None, "price": None},
        {"title": "", "price": 0},
    ]
    print("Одно поле:", list(field(goods, "title")))
    print("Два поля:", list(field(goods, "title", "price")))
