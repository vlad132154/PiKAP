from behave import when, then
from sampler import gen_random


@when("запрошено {count:d} чисел от {low:d} до {high:d}")
def generate(context, count, low, high):
    context.bounds = low, high
    context.error = None
    try:
        context.values = list(gen_random(count, low, high))
    except ValueError as error:
        context.error = error


@then("получено {count:d} чисел внутри границ")
def check_count(context, count):
    low, high = context.bounds
    assert context.error is None
    assert len(context.values) == count
    assert all(low <= n <= high for n in context.values)


@then("результат равен {expected}")
def exact_values(context, expected):
    assert context.error is None
    assert context.values == [int(x) for x in expected.split(",")]


@then("получена ошибка границ")
def check_error(context):
    assert isinstance(context.error, ValueError)
