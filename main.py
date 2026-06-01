from graph import Graph
import random

from algorithms import (
    bfs,
    dfs,
    connected_components,
    detect_cycle,
    bfs_coloring,
    find_cliques,
    detect_communities
)

from analysis import (
    classify_graph,
    classify_components,
)

from visualization import draw

n = int(input("Entrer le nombre de noeuds (n) : "))

g = Graph()
g.generate_connected_graph(n,0.05)

print("\nGraphe : ")
g.print_graph()
start = random.choice(list(g.graph.keys()))

print("\nBFS : ")
print(bfs(g, start))
print("\nDFS :")
print(dfs(g, start))
print("\nComponents : ")
components = connected_components(g)
for comp in components:
    print(comp)

print("\nCYCLE :")
print(detect_cycle(g))

print("\n ----- Graphe Classification ---- ")
result = classify_graph(g)
for k, v in result.items():
    print(k, ":", v)

print("\nComponent classification ")

for comp in classify_components(g):
    print(comp)

print("\nCliques : ")

cliques = find_cliques(g)

for clique in cliques:
    print(clique)

print("\n Communauté : ")

communities = detect_communities(g)

for i, community in enumerate(
    communities,
    start=1
):

    print(f"\nCommunauté {i}")
    print("Taille :", len(community))
    print("Nodes :", sorted(community))

colors = bfs_coloring(g, start)

print("\nColors : ")
print(colors)

print(
    "\nNombre de couleurs utilisées :",
    len(set(colors.values()))
)

# Visualisation 
draw(g, colors)