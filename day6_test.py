import matplotlib.pyplot as plt
import networkx as nx
import pytest

from day6 import create_graph


# @pytest.mark.parametrize(
#     "button_num, display_num, expected",
#     [
#         (3, 0, 3),
#         (3, 3, 33),
#         (4, 5, 54),
#         (0, 0, 0),
#         (7, 134, 1347),
#         (11, 6, 611),
#     ],
# )
def test_draw_graph() -> None:
    raw_connections = [
        "7-8\n",
        "6-9,8\n",
        "1-4,6\n",
        "5-7,6,2\n",
        "9-2,4\n",
        "3-1\n",
        "8-3\n",
    ]
    G = create_graph(list(raw_connections))
    nx.draw_spring(G, with_labels=True)
    plt.show()
