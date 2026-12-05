import itertools
from pathlib import Path
from typing import Iterator


def get_input(file: Path) -> str:
    with open(file) as f:
        return f.read()


D = {"r": 7, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def part1(program: str) -> int:
    distance = 0
    full_program = "r" + program
    for current, next_ in itertools.pairwise(full_program):
        diff = D[next_] - D[current]
        if diff == 0:
            distance += 6
        else:
            distance += diff % 6
    return distance


def part2(program: str) -> int:
    sorted_program = sorted(program, key=lambda c: D[c], reverse=True)
    sorted_program_str = "".join(sorted_program)
    # print(sorted_program_str)
    return part1(sorted_program_str)


if __name__ == "__main__":
    program = (get_input(Path("../../data/inputs/day02.txt")))
    # print(part1(program))
    print(part2(program))
