import networkx as nx
from itertools import combinations


def create_graph_from_file(filename: str) -> nx.Graph:
    with open(filename, "r") as instruction_manual:
        instructions = [x.strip() for x in instruction_manual.readlines()]

    G = nx.Graph()
    for instruction in instructions:
        node, connections = instruction.split("-")
        edges = connections.split(",")
        for edge in edges:
            G.add_edge(node, edge)

    return G


def get_corners(G: nx.Graph) -> list:
    corners = []
    for node in G.nodes():
        if len(G.edges(node)) == 2:
            corners.append(node)
    return corners


def get_min_distance_to_side(G: nx.Graph, side_path, node) -> int:

    min_distance = min(
        nx.shortest_path_length(G, source=node, target=side_node)
        for side_node in side_path
    )

    return min_distance


def get_sides(G: nx.Graph, corners: list) -> list:

    paths = []
    for corner_1, corner_2 in combinations(corners, r=2):
        paths.append(nx.shortest_path(G, source=corner_1, target=corner_2))

    side_paths = sorted(paths, key=len)[:4]

    return side_paths


def get_side_to_node_distances(G: nx.Graph, side_paths: list, nodes) -> dict:

    side_to_node_distance = {}
    for i, side_path in enumerate(side_paths):
        distance = {}
        for node in nodes:
            distance[node] = get_min_distance_to_side(G, side_path, node)
        side_to_node_distance[i] = distance

    return side_to_node_distance


def get_axis_and_offset(
    side_to_node_distance: dict, node_coordinates: dict, side_paths: list
) -> tuple[list, int, list, int]:

    for side in side_to_node_distance.keys():
        if (
            side_to_node_distance[side]["1"] - side_to_node_distance[side]["2"]
            == node_coordinates["1"][0] - node_coordinates["2"][0]
        ):
            # x-axis
            x_offset = node_coordinates["1"][0] - side_to_node_distance[side]["1"]
            x_axis = side_paths[side]

        if (
            side_to_node_distance[side]["1"] - side_to_node_distance[side]["2"]
            == node_coordinates["1"][1] - node_coordinates["2"][1]
        ):
            y_offset = node_coordinates["1"][1] - side_to_node_distance[side]["1"]
            y_axis = side_paths[side]

    return x_axis, x_offset, y_axis, y_offset


def get_coordinate(
    G: nx.Graph, x_axis, x_offset, y_axis, y_offset, node
) -> tuple[int, int]:
    x_coordinate = get_min_distance_to_side(G, x_axis, node) + x_offset
    y_coordinate = get_min_distance_to_side(G, y_axis, node) + y_offset

    return x_coordinate, y_coordinate


def get_node_coordinate(
    G: nx.Graph, sample_node_coordinates: dict, node
) -> tuple[int, int]:
    corners = get_corners(G)
    side_paths = get_sides(G, corners)
    side_to_node_distance = get_side_to_node_distances(
        G, side_paths, sample_node_coordinates.keys()
    )

    x_axis, x_offset, y_axis, y_offset = get_axis_and_offset(
        side_to_node_distance, sample_node_coordinates, side_paths
    )

    node_coordinate = get_coordinate(G, x_axis, x_offset, y_axis, y_offset, node)

    return node_coordinate


G = create_graph_from_file("sample.txt")
sample_node_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
assert get_node_coordinate(G, sample_node_coordinates, "7") == (12, 22)


G = create_graph_from_file("input.txt")
sample_node_coordinates = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
print(get_node_coordinate(G, sample_node_coordinates, "2026"))
