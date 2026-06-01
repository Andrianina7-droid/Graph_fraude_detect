import matplotlib.pyplot as plt
import networkx as nx

def draw(graph, colors=None):

    G = nx.Graph()

    for u in graph.graph:

        for v in graph.graph[u]:

            G.add_edge(u, v)

    plt.figure(figsize=(10, 8))

    pos = nx.kamada_kawai_layout(G)

    if colors:

        palette = [
            "red",
            "blue",
            "green",
            "orange",
            "purple",
            "yellow",
            "pink",
            "brown"
        ]

        node_colors = [

            palette[
                colors.get(node, 0)
                % len(palette)
            ]

            for node in G.nodes()
        ]

    else:

        node_colors = "lightblue"

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=node_colors,
        node_size=700,
        font_size=10
    )

    plt.title("Graph Visualization")

    plt.show()