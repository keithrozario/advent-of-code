import pathlib


def get_points(grid: list[list[str]]) -> list[tuple[int, int]]:
    """
    Gets the co-ordinates (r,c) of every hash/point
    """
    point_coordinates = [
        (r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == "#"
    ]

    return point_coordinates


def count_squares_from_file(filepath: pathlib.Path) -> int:

    with open(filepath, "r") as input_file:
        grid = [list(line.strip()) for line in input_file]

    points = get_points(grid)
    return count_squares(points, grid)


def count_squares(points: list[tuple[int, int]], grid: list[list[str]]) -> int:
    """
    find a '#' along the top-right walk_diagonal
    """

    num_squares = 0
    for top_left_point in points:
        top_right_points = [
            x
            for x in points
            if x[0] <= top_left_point[0]
            and x[1] > top_left_point[1]
            and x != top_left_point
        ]
        # print(f"{top_left_point} : {top_right_points}")
        for top_right_point in top_right_points:
            delta_row = top_right_point[0] - top_left_point[0]  # -2
            delta_col = top_right_point[1] - top_left_point[1]  # 4
            bottom_right_point = (
                top_left_point[0] + delta_col,
                top_left_point[1] - delta_row,
            )
            bottom_left_point = (
                top_right_point[0] + delta_col,
                top_right_point[1] - delta_row,
            )

            if bottom_left_point in points and bottom_right_point in points:
                num_squares += 1
    return num_squares


assert count_squares_from_file(pathlib.Path("sample6.txt")) == 1
assert count_squares_from_file(pathlib.Path("sample5.txt")) == 6
assert count_squares_from_file(pathlib.Path("sample4.txt")) == 196
assert count_squares_from_file(pathlib.Path("sample1.txt")) == 5
assert (count_squares_from_file(pathlib.Path("input.txt"))) == 821
