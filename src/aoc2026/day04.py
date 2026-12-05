from pathlib import Path


def get_input(file: Path) -> list[str]:
    with open(file) as f:
        return [line.strip("\n") for line in f.readlines()]


def smallest_cycle(barcode: str) -> int:
    known_positions = [i for i in range(len(barcode)) if barcode[i] != "?"]
    diffs = {
        j - i
        for i in known_positions
        for j in known_positions
        if j > i and barcode[i] != barcode[j]
    }
    if len(diffs) == 0:
        smallest_cycle_length = 1
    else:
        smallest_cycle_length = min(
            i
            for i in range(2, len(barcode) + 1)
            if not any(diff % i == 0 for diff in diffs)
        )
    return smallest_cycle_length


def part1(input_: list[str]) -> int:
    return sum(smallest_cycle(barcode) for barcode in input_)


def part2(input_: list[str]) -> int:
    big_input = "".join(input_)
    return smallest_cycle(big_input)


if __name__ == "__main__":
    input_ = get_input(Path("../../data/inputs/day04.txt"))
    print(part1(input_))
    print(part2(input_))
