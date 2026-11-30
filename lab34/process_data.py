"""Задача 7. Цепочка обработки исходных вакансий."""
import json
import random
import sys
from pathlib import Path

if __package__:
    from .field import field
    from .gen_random import gen_random
    from .unique import Unique
    from .print_result import print_result
    from .cm_timer import cm_timer_1
else:
    from field import field
    from gen_random import gen_random
    from unique import Unique
    from print_result import print_result
    from cm_timer import cm_timer_1


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(lambda value: value.casefold().startswith("программист"), arg))


@print_result
def f3(arg):
    return list(map(lambda value: value + " с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100000, 200000)
    return [f"{job}, зарплата {pay} руб." for job, pay in zip(arg, salaries)]


def main():
    if len(sys.argv) > 2:
        print("Использование: python process_data.py [путь.json]")
        return 2
    path = (Path(sys.argv[1]) if len(sys.argv) == 2
            else Path(__file__).parent / "data_light.json")
    try:
        with path.open(encoding="utf-8-sig") as source:
            data = json.load(source)
        if not isinstance(data, list):
            raise ValueError("JSON должен содержать список словарей")
        if not all(isinstance(item, dict) for item in data):
            raise ValueError("Каждая вакансия должна быть словарём")
    except (OSError, ValueError) as error:
        print("Ошибка чтения данных:", error)
        return 1
    random.seed(42)
    with cm_timer_1():
        f4(f3(f2(f1(data))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
