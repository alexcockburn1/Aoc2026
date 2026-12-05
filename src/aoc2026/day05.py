import math
from collections.abc import Callable
from pathlib import Path


def get_input(file: Path) -> str:
    with open(file) as f:
        return f.read()


def append_(to_append: int) -> Callable[[int], int]:
    return lambda val: int(str(val) + str(to_append))


def mult(to_mult: int) -> Callable[[int], int | int]:
    return lambda val: to_mult * val


def div(to_div: int) -> Callable[[int], int]:
    return lambda val: math.floor(val / to_div)


def sub(from_: int, to: int) -> Callable[[int], int]:
    return lambda val: int(str(val).replace(str(from_), str(to)))


def oct_(val: int) -> int:
    return int(oct(val)[2:])


def bksp(val: int) -> int:
    return val // 10


def clamp_op(op: Callable[[int], int]) -> Callable[[int], int]:
    def clamp(val: int) -> int:
        res = op(val)
        if res < 10000:
            return res
        return val

    return clamp


example_ops = [append_(9), mult(9), div(2), sub(1, 9), oct_, bksp]


def push_buttons(reached_numbers: set[int], depth: int, ops) -> set[int]:
    if depth == 0:
        return reached_numbers
    next_reached_numbers = {op(num) for num in reached_numbers for op in ops}
    return push_buttons(next_reached_numbers, depth - 1, ops)


def part2(ops):
    current_numbers = {0}
    i = 0
    while True:
        one_step = {clamp_op(op)(num) for num in current_numbers for op in ops}
        if one_step.issubset(current_numbers):
            break
        else:
            current_numbers = current_numbers.union(one_step)
        i += 1
        if i == 20:
            break

    return sum(current_numbers)


def part1() -> int:
    return sum(push_buttons({0}, 3, example_ops))


if __name__ == "__main__":
    print(part1())
    print(part2(example_ops))
