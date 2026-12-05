from pathlib import Path


def get_input(file: Path) -> list[list[str]]:
    with open(file) as f:
        return [[char for char in line.strip("\n")] for line in f.readlines()]


def parse(file: Path) -> list[list[tuple[int, int]]]:
    parsed = []
    with open(file) as f:
        for row, line in enumerate(f.readlines()):
            if "#" in line:
                parsed.append([(row, col) for col, c in enumerate(line) if c == "#"])
        return parsed


def part1(input_: list[list[tuple[int, int]]]) -> int:
    unique_positions = {pos for row in input_ for pos in row}
    count_squares = 0
    for row in input_:
        if len(row) == 1:
            continue
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                nw = row[i]
                ne = row[j]
                candidate_side_length = ne[1] - nw[1]
                sw = (nw[0] + candidate_side_length, nw[1])
                se = (nw[0] + candidate_side_length, nw[1] + candidate_side_length)
                if all(corner in unique_positions for corner in (nw, ne, sw, se)):
                    count_squares += 1
    return count_squares


def part2(input_: list[list[tuple[int, int]]]) -> int:
    flattened_positions = {pos for row in input_ for pos in row}
    count_squares = 0
    for c1 in flattened_positions:
        candidate_positions_vectors = []
        for candidate in flattened_positions:
            if candidate[0] > c1[0] and candidate[1] >= c1[1]:
                vector = (candidate[0] - c1[0], candidate[1] - c1[1])
                candidate_positions_vectors.append((candidate, vector))
        # print(f"{candidate_positions_vectors=}")
        for c2, vector in candidate_positions_vectors:
            c3 = (c2[0] + vector[1], c2[1] - vector[0])
            c4 = (c1[0] + vector[1], c1[1] - vector[0])
            if all(corner in flattened_positions for corner in (c3, c4)):
                # print(c1, c2, c3, c4)
                count_squares += 1
    return count_squares


if __name__ == "__main__":
    parsed = parse(Path("../../data/inputs/day03.txt"))
    print(part1(parsed))
    print(part2(parsed))
