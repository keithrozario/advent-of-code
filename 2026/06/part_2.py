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


G = create_graph_from_file("sample.txt")
corners = get_corners(G)

paths = []
for corner_1, corner_2 in combinations(corners, r=2):
    paths.append(nx.shortest_path(G, source=corner_1, target=corner_2))
perimeter_paths = sorted(paths, key=len)[:4]


def get_distance_to_perimeters(G: nx.Graph, perimeter_paths, node) -> dict:

    perimeter_distances = {}
    for perimeter_index, perimeter_path in enumerate(perimeter_paths):
        distance_to_perimeter = 1_000
        for perimeter_node in perimeter_path:
            if (
                nx.shortest_path_length(G, source=perimeter_node, target=node)
                < distance_to_perimeter
            ):
                distance_to_perimeter = nx.shortest_path_length(G, perimeter_node, node)
        perimeter_distances[perimeter_index] = distance_to_perimeter

    return perimeter_distances


node_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}

for perimeter_path in perimeter_paths:


