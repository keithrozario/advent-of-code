import pathlib
from itertools import combinations


def count_squares(grid: list[list[str]]) -> int:
    num_squares = 0

    for line_number, line in enumerate(grid):
        for (i, left_cell), (j, right_cell) in combinations(enumerate(line), 2):
            # print(f"col: {i}, {left_cell}, col: {j}, {right_cell}")
            if left_cell == "#" and right_cell == "#":
                distance = j - i
                # horizontal distance == vertical distance of the points in a square
                if line_number + distance <= len(grid) - 1:
                    if (
                        grid[line_number + distance][i] == "#"
                        and grid[line_number + distance][j] == "#"
                    ):
                        num_squares += 1

    return num_squares


def count_squares_from_file(filepath: pathlib.Path) -> int:

    with open(filepath, "r") as input_file:
        grid = [list(line.strip()) for line in input_file]

    num_squares = count_squares(grid)
    return num_squares


assert count_squares_from_file(pathlib.Path("sample1.txt")) == 1
assert count_squares_from_file(pathlib.Path("sample2.txt")) == 5
assert count_squares_from_file(pathlib.Path("sample3.txt")) == 30

print(count_squares_from_file(pathlib.Path("input.txt")))
