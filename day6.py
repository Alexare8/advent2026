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


def subtract_coords(first_coord, second_coord: Coord) -> Coord:
    return (first_coord[0] - second_coord[0], first_coord[1] - second_coord[1])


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

    corners = [node for node, value in eccen.items() if value == max(eccen.values())]
    first_corner = corners[0]
    corners.sort(key=lambda a: nx.shortest_path_length(light_grid, a, first_corner))

    # Set up each of the 8 possibilities for order of corners in top-left, bottom-left, top-right, bottom-right order
    corner_permutations = [
        [corners[0], corners[1], corners[2], corners[3]],
        [corners[0], corners[2], corners[1], corners[3]],
        [corners[1], corners[0], corners[3], corners[2]],
        [corners[1], corners[3], corners[0], corners[2]],
        [corners[2], corners[0], corners[3], corners[1]],
        [corners[2], corners[3], corners[0], corners[1]],
        [corners[3], corners[1], corners[2], corners[0]],
        [corners[3], corners[2], corners[1], corners[0]],
    ]

    points_of_interest = list(fixed_points.keys())
    points_of_interest.append(target)

    for top_left, bottom_left, top_right, bottom_right in corner_permutations:
        grid = []
        left_edge = nx.shortest_path(light_grid, top_left, bottom_left)
        right_edge = nx.shortest_path(light_grid, top_right, bottom_right)
        for i in range(len(left_edge)):
            grid.append(nx.shortest_path(light_grid, left_edge[i], right_edge[i]))

        relative_coords = {}
        for point in points_of_interest:
            for u, row in enumerate(grid):
                done = False
                for v, node in enumerate(row):
                    if node == point:
                        relative_coords[node] = (u, v)
                        done = True
                        break
                if done:
                    break

        offsets = {
            node: subtract_coords(relative_coords[node], fixed_points[node])
            for node in fixed_points
        }
        if offsets["1"] == offsets["2"] and offsets["1"] == offsets["3"]:
            target_coords = subtract_coords(relative_coords[target], offsets["1"])
            print(f"Target node {target} at coordinates {target_coords}")
            return

    raise RuntimeError("Failed to find coordinates for target node")


if __name__ == "__main__":
    main()
