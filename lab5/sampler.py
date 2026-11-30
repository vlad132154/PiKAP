"""Генератор из gen_random.py. Источник чисел можно подменить в тесте."""
from random import randint


def gen_random(num_count, begin, end, *, draw=randint):
    if num_count < 0 or begin > end:
        raise ValueError("Недопустимые количество или границы")
    for _ in range(num_count):
        yield draw(begin, end)
