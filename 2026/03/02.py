import pathlib
from itertools import combinations
from collections import defaultdict, Counter


def get_points(grid: list[list[str]]) -> list[tuple[int, int]]:
    """
    Gets the co-ordinates (r,c) of every hash/point
    """
    point_coordinates = [
        (r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == "#"
    ]

    return point_coordinates


def get_common_point(edge_1: tuple[int, int], edge_2: tuple[int, int]) -> dict:
    """
    returns the common point between two edges, and the uncommon points.
    returns None is no common point
    """
    points = [edge_1[0], edge_1[1], edge_2[0], edge_2[1]]
    common_point = ()
    for i, point in enumerate(points):
        for next_point in points[i + 1 :]:
            if next_point == point:
                common_point = point
                points.remove(common_point)
                points.remove(common_point)
                break
        if common_point:
            break

    return {"common": common_point, "uncommon": points}


def count_squares(points: list[tuple[int, int]]) -> int:
    num_squares = 0
    distances_squared = defaultdict(list)
    for (row_a, col_a), (row_b, col_b) in combinations(points, 2):
        distance_squared_a_b = (row_a - row_b) ** 2 + (col_a - col_b) ** 2
        distances_squared[distance_squared_a_b].append(((row_a, col_a), (row_b, col_b)))

    # only look at edges with more than 4, and if there are edges that are twice the distance
    edges_by_distance = [
        (distance, edges)
        for distance, edges in distances_squared.items()
        if len(edges) > 3 and 2 * distance in distances_squared.keys()
    ]

    # now all equal distant points are grouped together
    for index_distance, (_, edges) in enumerate(edges_by_distance):
        for i, edge in enumerate(edges):
            # look for a match in the remainin edges:
            for next_edge in edges[i + 1 :]:
                intersection = get_common_point(edge, next_edge)
                if intersection["common"]:
                    # Calculate dot product
                    # dot product is zero if the lines intersect at 90 degrees
                    dot_product = (
                        intersection["uncommon"][0][0] - intersection["common"][0]
                    ) * (intersection["uncommon"][1][0] - intersection["common"][0]) + (
                        intersection["uncommon"][0][1] - intersection["common"][1]
                    ) * (intersection["uncommon"][1][1] - intersection["common"][1])
                    if not dot_product:
                        row_corner = (
                            intersection["uncommon"][0][0]
                            + intersection["uncommon"][1][0]
                            - intersection["common"][0]
                        )
                        col_corner = (
                            intersection["uncommon"][0][1]
                            + intersection["uncommon"][1][1]
                            - intersection["common"][1]
                        )
                        if (row_corner, col_corner) in points:
                            num_squares += 1
        print(f"{index_distance}")
    return int(num_squares / 4)


def count_squares_from_file(filepath: pathlib.Path) -> int:

    with open(filepath, "r") as input_file:
        grid = [list(line.strip()) for line in input_file]

    points = get_points(grid)
    num_squares = count_squares(points)
    print(f"Num Square: {num_squares}")
    return num_squares


assert count_squares_from_file(pathlib.Path("sample6.txt")) == 1
assert count_squares_from_file(pathlib.Path("sample5.txt")) == 6
assert count_squares_from_file(pathlib.Path("sample4.txt")) == 196
assert count_squares_from_file(pathlib.Path("sample1.txt")) == 5
assert (count_squares_from_file(pathlib.Path("input.txt"))) == 821
