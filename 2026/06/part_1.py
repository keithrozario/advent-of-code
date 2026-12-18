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


G = create_graph_from_file("input.txt")
corners = get_corners(G)

paths = []
for corner_1, corner_2 in combinations(corners, r=2):
    paths.append(nx.shortest_path(G, source=corner_1, target=corner_2))

shortest_paths = sorted(paths, key=len)
parallel_path_1 = shortest_paths[0]
mid_point_1 = parallel_path_1[len(parallel_path_1) // 2]

for short_path in shortest_paths[1:4]:
    if short_path[0] != parallel_path_1[0] and short_path[-1] != parallel_path_1[-1]:
        parallel_path_2 = short_path
        mid_point_2 = parallel_path_2[len(parallel_path_2) // 2]

mid_path = nx.shortest_path(G, mid_point_1, mid_point_2)
middle_point = mid_path[len(mid_path) // 2]

print(middle_point)
