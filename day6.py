import sys

import matplotlib.pyplot as plt
import networkx as nx

type Coord = tuple[int, int]


def create_graph(raw_connections: list[str]) -> nx.Graph:
    light_grid = nx.Graph()
    for line in raw_connections:
        node, connections = line.split("-")
        connections = connections.strip().split(",")
        for connection in connections:
            light_grid.add_edge(node, connection)

    return light_grid


# def find_bounds(graph: Graph, fixed_points: dict[str, Coord]) -> tuple[Coord, Coord]:
#     return ((0, 0), (100, 100))


def main() -> None:
    with open("day6_input.txt") as input:
        raw_connections = input.readlines()
    light_grid = create_graph(raw_connections)

    # visualize the graph
    if len(sys.argv) == 2 and sys.argv[1] == "draw":
        nx.draw_kamada_kawai(light_grid, with_labels=True)
        plt.show()

    eccen = nx.eccentricity(light_grid)
    if type(eccen) != dict:
        raise ValueError("Failed to find eccentricity")

    center = next(node for node, value in eccen.items() if value == min(eccen.values()))
    print(f"Central Node: {center}")

    # TEST data
    # fixed_points = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    # target = "7"

    # REAL data
    fixed_points = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    target = "2026"

    manhattan_dists = {
        node: (len(nx.shortest_path(light_grid, node, target)) - 1)
        for node in fixed_points
    }

    candidate_coords = set()
    for fixed_node, distance in manhattan_dists.items():
        new_candidates = set()
        fixed_x, fixed_y = fixed_points[fixed_node]
        x = distance
        y = 0
        while x >= 0:
            new_candidates.add((fixed_x + x, fixed_y + y))
            new_candidates.add((fixed_x - x, fixed_y + y))
            new_candidates.add((fixed_x + x, fixed_y - y))
            new_candidates.add((fixed_x - x, fixed_y - y))
            x -= 1
            y += 1

        if len(candidate_coords) == 0:
            candidate_coords = new_candidates
        else:
            candidate_coords &= new_candidates

    if len(candidate_coords) != 1:
        raise RuntimeError("Failed to resolve single candidate.")
    target_coord = candidate_coords.pop()
    print(f"Node {target} is at: {target_coord[0]}, {target_coord[1]}")


if __name__ == "__main__":
    main()
