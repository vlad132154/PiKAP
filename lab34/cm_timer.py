"""Задача 6. Два способа измерить время блока кода."""
from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self.started = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"time: {perf_counter() - self.started:.6f}")
        return False


@contextmanager
def cm_timer_2():
    started = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter() - started:.6f}")


if __name__ == "__main__":
    print("Класс, ожидание 0.1 с:")
    with cm_timer_1():
        sleep(0.1)
    print("contextlib, ожидание 0.1 с:")
    with cm_timer_2():
        sleep(0.1)
    print("Измерение при исключении:")
    try:
        with cm_timer_2():
            raise ValueError("тестовая ошибка")
    except ValueError as error:
        print("Исключение передано наружу:", error)
