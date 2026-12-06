import sys

import matplotlib.pyplot as plt
import networkx as nx


def create_graph(raw_connections: list[str]) -> nx.Graph:
    light_grid = nx.Graph()
    for line in raw_connections:
        node, connections = line.split("-")
        connections = connections.strip().split(",")
        for connection in connections:
            light_grid.add_edge(node, connection)

    return light_grid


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


if __name__ == "__main__":
    main()
