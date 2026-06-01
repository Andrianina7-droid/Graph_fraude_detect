import random

class Graph:

    def __init__(self):
        self.graph = {}

    def add_node(self, node):

        if node not in self.graph:
            self.graph[node] = set()

    def add_edge(self, u, v):

        if u == v:
            return

        self.add_node(u)
        self.add_node(v)

        self.graph[u].add(v)
        self.graph[v].add(u)

    def print_graph(self):

        for node in sorted(self.graph):
            print(node, "->", sorted(self.graph[node]))

    def generate_connected_graph(self, n, p):

        # création des sommets
        for i in range(n):
            self.add_node(i)

        # arbre couvrant aléatoire
        for i in range(1, n):

            parent = random.randint(0, i - 1)

            self.add_edge(i, parent)

        # ajout d'arêtes aléatoires
        for i in range(n):
            for j in range(i + 1, n):
                if j not in self.graph[i]:
                    if random.random() < p:
                        self.add_edge(i, j)