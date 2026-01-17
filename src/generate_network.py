import networkx as nx
import random
import math

def create_wsn(n=35, area=100, radius=30):
    G = nx.Graph()
    pos = {}

    for i in range(n):
        x, y = random.uniform(0, area), random.uniform(0, area)
        pos[i] = (x, y)
        G.add_node(i, energy=0.05)

    for i in range(n):
        for j in range(i+1, n):
            d = math.dist(pos[i], pos[j])
            if d <= radius:
                G.add_edge(i, j, distance=d)

    return G, pos
