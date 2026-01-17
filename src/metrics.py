import networkx as nx

def compute_graph_metrics(G):
    metrics = {}

    metrics["avg_degree"] = sum(dict(G.degree()).values()) / len(G)
    metrics["density"] = nx.density(G)
    metrics["clustering"] = nx.average_clustering(G)
    metrics["betweenness"] = nx.betweenness_centrality(G)
    metrics["closeness"] = nx.closeness_centrality(G)
    metrics["wiener"] = nx.wiener_index(G)

    # SAFE average path length
    if nx.is_connected(G):
        metrics["avg_path_length"] = nx.average_shortest_path_length(G)
    else:
        largest_cc = max(nx.connected_components(G), key=len)
        subG = G.subgraph(largest_cc)
        metrics["avg_path_length"] = nx.average_shortest_path_length(subG)

    return metrics
