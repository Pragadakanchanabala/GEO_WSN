import networkx as nx

def form_chain(G):
    return list(nx.minimum_spanning_tree(G).nodes())
