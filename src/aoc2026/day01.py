from collections import Counter
from collections.abc import Iterator
from pathlib import Path


def get_input(file: Path) -> Iterator[str]:
    with open(file) as f:
        for line in f:
            yield line.strip("\n")


def solve(path: Path, reverse: bool) -> int:
    input_data = [int(n) for n in get_input(path)]
    c = Counter(input_data)
    top3 = sorted([(k, v) for k, v in c.items()], key=lambda p: p[1], reverse=reverse)[
        :3
    ]
    return top3[0][0] * top3[1][0] * top3[2][0]


def part1(path: Path) -> int:
    return solve(path, True)


def part2(path: Path) -> int:
    return solve(path, False)


if __name__ == "__main__":
    input_path = Path("../../data/inputs/day01.txt")
    print(part1(input_path))
    print(part2(input_path))
