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


def get_min_distance_to_perimeter(G: nx.Graph, perimeter_path, node) -> int:

    min_distance = min(
        nx.shortest_path_length(G, source=node, target=perimeter_node)
        for perimeter_node in perimeter_path
    )

    return min_distance


def get_perimeters(G: nx.Graph, corners: list) -> list:

    paths = []
    for corner_1, corner_2 in combinations(corners, r=2):
        paths.append(nx.shortest_path(G, source=corner_1, target=corner_2))

    perimeter_paths = sorted(paths, key=len)[:4]

    return perimeter_paths


def get_perimeter_to_node_distances(G: nx.Graph, perimeter_paths: list, nodes):

    perimeter_to_node_distance = {}
    for i, perimeter_path in enumerate(perimeter_paths):
        distance = {}
        for node in nodes:
            distance[node] = get_min_distance_to_perimeter(G, perimeter_path, node)
        perimeter_to_node_distance[i] = distance

    return perimeter_to_node_distance


def get_axis_and_offset(
    perimeter_to_node_distance: dict, node_coordinates: dict
) -> tuple:

    for perimeter in perimeter_to_node_distance.keys():
        if (
            perimeter_to_node_distance[perimeter]["1"]
            - perimeter_to_node_distance[perimeter]["2"]
            == node_coordinates["1"][0] - node_coordinates["2"][0]
        ):
            # x-axis
            x_offset = (
                node_coordinates["1"][0] - perimeter_to_node_distance[perimeter]["1"]
            )
            x_axis = perimeter_paths[perimeter]

        if (
            perimeter_to_node_distance[perimeter]["1"]
            - perimeter_to_node_distance[perimeter]["2"]
            == node_coordinates["1"][1] - node_coordinates["2"][1]
        ):
            y_offset = (
                node_coordinates["1"][1] - perimeter_to_node_distance[perimeter]["1"]
            )
            y_axis = perimeter_paths[perimeter]

    return x_axis, x_offset, y_axis, y_offset


def get_coordinate(G: nx.Graph, x_axis, x_offset, y_axis, y_offset, node):
    x_coordinate = get_min_distance_to_perimeter(G, x_axis, node) + x_offset
    y_coordinate = get_min_distance_to_perimeter(G, y_axis, node) + y_offset

    return x_coordinate, y_coordinate


G = create_graph_from_file("sample.txt")
node_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}

corners = get_corners(G)
perimeter_paths = get_perimeters(G, corners)
perimeter_to_node_distance = get_perimeter_to_node_distances(
    G, perimeter_paths, node_coordinates.keys()
)

x_axis, x_offset, y_axis, y_offset = get_axis_and_offset(
    perimeter_to_node_distance, node_coordinates
)

assert get_coordinate(G, x_axis, x_offset, y_axis, y_offset, "7") == (12, 22)

G = create_graph_from_file("input.txt")
node_coordinates = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

corners = get_corners(G)
perimeter_paths = get_perimeters(G, corners)
perimeter_to_node_distance = get_perimeter_to_node_distances(
    G, perimeter_paths, node_coordinates.keys()
)

x_axis, x_offset, y_axis, y_offset = get_axis_and_offset(
    perimeter_to_node_distance, node_coordinates
)

print(get_coordinate(G, x_axis, x_offset, y_axis, y_offset, "2026"))
