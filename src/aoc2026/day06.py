from itertools import groupby
from pathlib import Path
from typing import NewType

Graph = NewType("Graph", dict[str, set[str]])
Grid = NewType("Grid", list[list[str]])


def get_input(file: Path) -> Graph:
    edges = []
    with open(file) as f:
        for line in f:
            line = line.strip("\n")
            node, neighbour_str = line.split("-")
            neighbours = neighbour_str.split(",")
            edges.extend((node, neighbour) for neighbour in neighbours)
            edges.extend((neighbour, node) for neighbour in neighbours)

    return Graph(
        {k: {n[1] for n in g} for k, g in groupby(sorted(edges), key=lambda e: e[0])}
    )


def get_grid(graph: Graph) -> Grid:
    corner = next(k for k in graph if len(graph[k]) == 2)
    next_node = next(iter(graph[corner]))
    first_row = [corner, next_node]
    while len(graph[next_node]) != 2:
        assert len(graph[next_node]) == 3
        next_node = next(
            n
            for n in iter(graph[next_node])
            if len(graph[n]) < 4 and n not in first_row
        )
        first_row.append(next_node)
    grid = [first_row]
    for _ in range(len(first_row) - 1):
        frontier = grid[-1]
        prev_frontier = [] if len(grid) == 1 else grid[-2]
        grid.append(
            [
                next(n for n in iter(graph[f]) if n not in frontier + prev_frontier)
                for f in frontier
            ]
        )
    return Grid(grid)


def part1(grid: Grid) -> str:
    mid_index = int((len(grid) - 1) / 2)
    return grid[mid_index][mid_index]


def get_coordinate(grid: Grid, num: str) -> tuple[int, int]:
    row_index = next(i for i, r in enumerate(grid) if num in r)
    col_index = next(i for i, n in enumerate(grid[row_index]) if n == num)
    return row_index, col_index


def part2(grid: Grid) -> None:
    coord1 = get_coordinate(grid, "1")
    coord2 = get_coordinate(grid, "2")
    coord3 = get_coordinate(grid, "3")
    one_two = (coord2[0] - coord1[0], coord2[1] - coord1[1])
    one_three = (coord3[0] - coord1[0], coord3[1] - coord1[1])
    coord1_expected = (47, 30)
    coord2_expected = (29, 59)
    coord3_expected = (56, 35)
    one_two_expected = (
        coord2_expected[0] - coord1_expected[0],
        coord2_expected[1] - coord1_expected[1],
    )
    one_three_expected = (
        coord3_expected[0] - coord1_expected[0],
        coord3_expected[1] - coord1_expected[1],
    )
    print("Actual")
    print(f"{one_two=}")
    print(f"{one_three=}")
    print("Expected")
    print(f"{one_two_expected=}")
    print(f"{one_three_expected=}")

    print(f"Coords of 2026: {get_coordinate(grid, '2026')}")
    # I didn't bother to write the code, but it's easy enough to just inspect the
    # information printed above to deduce what the reflections/orientations/translations
    # need to be.  I'm not writing it here because AoC doesn't like you to leak
    # the input data


if __name__ == "__main__":
    graph = get_input(Path("../../data/inputs/day06.txt"))
    grid = get_grid(graph)
    print(part1(grid))
    part2(grid)
