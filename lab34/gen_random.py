"""Задача 2. Генератор случайных целых чисел."""
import random


def gen_random(num_count, begin, end):
    if num_count < 0 or begin > end:
        raise ValueError("Нужны count >= 0 и begin <= end")
    for _ in range(num_count):
        yield random.randint(begin, end)


if __name__ == "__main__":
    random.seed(42)  # Воспроизводимый пример, не часть генератора.
    print("5 чисел от 1 до 3:", list(gen_random(5, 1, 3)))
    print("Одинаковые границы:", list(gen_random(3, 7, 7)))
    print("Ноль элементов:", list(gen_random(0, 1, 3)))
