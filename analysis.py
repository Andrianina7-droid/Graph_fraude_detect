from algorithms import connected_components, detect_cycle
from graph import Graph
 # Densité 
def graph_density(graph):

    n = len(graph.graph)

    if n <= 1:
        return 0

    edges = sum(len(v) for v in graph.graph.values()) / 2

    return (2 * edges) / (n * (n - 1))


# Graph Classificaition
def classify_graph(graph):

    density = graph_density(graph)
    components = connected_components(graph)
    cycle = detect_cycle(graph)

    n = len(graph.graph)
    edges = sum(len(v) for v in graph.graph.values()) // 2

    # type de densité
    if density < 0.2:
        density_type = "Sparse"
    elif density < 0.5:
        density_type = "Medium"
    else:
        density_type = "Dense"

    # type de structure
    if len(components) > 1:
        structure = "Disconnected"
    elif cycle:
        structure = "Cyclic"
    else:
        structure = "Tree-like"


    if abs(density - 1.0) < 1e-9:
        subtype = "Clique"

    elif (not cycle) and edges == n - 1:
        subtype = "Tree"

    elif density > 0.5:
        subtype = "Dense Community"

    elif density < 0.2:
        subtype = "Sparse Community"

    else:
        subtype = "Medium Community"

    return {
        "density": round(density, 3),
        "density_type": density_type,
        "components": len(components),
        "structure": structure,
        "subtype": subtype
    }

# Components classification
def classify_components(graph):

    components = connected_components(graph)
    results = []

    for comp in components:

        subgraph = extract_subgraph(graph, comp)

        results.append({
            "nodes": len(comp),
            "classification": classify_graph(subgraph)
        })

    return results


def extract_subgraph(graph, nodes):

    nodes = set(nodes)

    sub = {node: [] for node in nodes}

    for u in nodes:
        for v in graph.graph[u]:
            if v in nodes:
                sub[u].append(v)

    # créer un objet Graph compatible

    new_graph = Graph()
    new_graph.graph = sub

    return new_graph