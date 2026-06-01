from collections import deque
from collections import Counter
import random

# BFS 
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neigh in graph.graph[node]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append(neigh)

    return order

# DFS

def dfs(graph, start):
    visited = set()
    order = []

    def rec(node):
        visited.add(node)
        order.append(node)

        for neigh in graph.graph[node]:

            if neigh not in visited:
                rec(neigh)

    rec(start)

    return order

# Connected Components 
def connected_components(graph):
    visited = set()
    components = []

    for node in graph.graph:
        if node not in visited:
            stack = [node]
            comp = []
            visited.add(node)
            while stack:
                current = stack.pop()
                comp.append(current)
                for neigh in graph.graph[current]:
                    if neigh not in visited:
                        visited.add(neigh)
                        stack.append(neigh)

            components.append(set(comp))

    return components

# Cycle detection

def detect_cycle(graph):
    visited = set()
    def dfs_cycle(node, parent):
        visited.add(node)
        for neigh in graph.graph[node]:
            if neigh not in visited:
                if dfs_cycle(neigh, node):
                    return True
            elif neigh != parent:
                return True

        return False

    for node in graph.graph:
        if node not in visited:

            if dfs_cycle(node, -1):
                return True

    return False


# Graph Coloring Algorithm

def bfs_coloring(graph, start):
    colors = {}
    visited = set([start])
    queue = deque([start])

    colors[start] = 0

    while queue:
        node = queue.popleft()
        for neigh in graph.graph[node]:
            if neigh not in visited:
                forbidden = {

                    colors[adj]
                    for adj in graph.graph[neigh]
                    if adj in colors

                }
                color = 0

                while color in forbidden:
                    color += 1

                colors[neigh] = color
                visited.add(neigh)
                queue.append(neigh)

    return colors

# Bron-Kerbosch
def bron_kerbosch(graph, R, P, X, cliques):

    if not P and not X:

        if len(R) >= 3:
            cliques.append(R.copy())

        return

    for node in list(P):

        neighbors = graph.graph[node]

        bron_kerbosch(
            graph,
            R | {node},
            P & neighbors,
            X & neighbors,
            cliques
        )

        P.remove(node)

        X.add(node)


def find_cliques(graph):

    cliques = []

    bron_kerbosch(
        graph,
        set(),
        set(graph.graph.keys()),
        set(),
        cliques
    )

    return cliques

def detect_communities(graph, max_iter=20):

    labels = {}

    # chaque sommet reçoit son propre label
    for node in graph.graph:
        labels[node] = node

    for _ in range(max_iter):

        nodes = list(graph.graph.keys())
        random.shuffle(nodes)

        changed = False

        for node in nodes:

            neighbor_labels = [
                labels[neigh]
                for neigh in graph.graph[node]
            ]

            if not neighbor_labels:
                continue

            most_common = Counter(
                neighbor_labels
            ).most_common(1)[0][0]

            if labels[node] != most_common:
                labels[node] = most_common
                changed = True

        if not changed:
            break

    communities = {}

    for node, label in labels.items():

        if label not in communities:
            communities[label] = []

        communities[label].append(node)

    return list(communities.values())