"""import matplotlib.pyplot as plt
import networkx as nx

def plot_network(G, pos, title):
    plt.figure(figsize=(6,6))
    nx.draw(G, pos, node_color="green", node_size=80, edge_color="gray")
    plt.title(title)
    plt.show()

def plot_energy(G, pos, title):
    import matplotlib.pyplot as plt
    import networkx as nx

    energies = [G.nodes[n]['energy'] for n in G.nodes()]

    plt.figure(figsize=(6,6))

    nodes = nx.draw_networkx_nodes(
        G, pos,
        node_color=energies,
        node_size=[e * 200 for e in energies],
        cmap=plt.cm.viridis
    )

    nx.draw_networkx_edges(G, pos, edge_color="gray")

    plt.colorbar(nodes, label="Energy")
    plt.title(title)
    plt.show()


def plot_cluster_heads(G, pos, chs, title):
    normal = [n for n in G.nodes() if n not in chs]
    plt.figure(figsize=(6,6))
    nx.draw_networkx_nodes(G, pos, nodelist=normal,
                           node_color="green", node_size=80)
    nx.draw_networkx_nodes(G, pos, nodelist=chs,
                           node_color="red", node_size=220)
    nx.draw_networkx_edges(G, pos, edge_color="gray")
    plt.title(title)
    plt.show()

def plot_lifetime(leach, heed, geo):
    plt.plot(leach, label="LEACH")
    plt.plot(heed, label="HEED")
    plt.plot(geo, label="GEO")
    plt.xlabel("Rounds")
    plt.ylabel("Alive Nodes")
    plt.legend()
    plt.title("Network Lifetime Comparison")
    plt.show()"""
import matplotlib
matplotlib.use("Agg")   # CRITICAL: disable GUI backend

import matplotlib.pyplot as plt
import networkx as nx

def plot_network(G, pos, title):
    plt.figure(figsize=(6,6))
    nx.draw(G, pos, node_color="green", node_size=80, edge_color="gray")
    plt.title(title)
    plt.savefig("../results/initial_topology.png")
    plt.close()

def plot_energy(G, pos, title):
    energies = [G.nodes[n]['energy'] for n in G.nodes()]
    plt.figure(figsize=(6,6))
    nodes = nx.draw_networkx_nodes(
        G, pos,
        node_color=energies,
        node_size=[e * 200 for e in energies],
        cmap=plt.cm.viridis
    )
    nx.draw_networkx_edges(G, pos, edge_color="gray")
    plt.colorbar(nodes, label="Energy")
    plt.title(title)
    plt.savefig("../results/energy_distribution.png")
    plt.close()

def plot_cluster_heads(G, pos, chs, title):
    normal = [n for n in G.nodes() if n not in chs]
    plt.figure(figsize=(6,6))
    nx.draw_networkx_nodes(G, pos, nodelist=normal,
                           node_color="green", node_size=80)
    nx.draw_networkx_nodes(G, pos, nodelist=chs,
                           node_color="red", node_size=220)
    nx.draw_networkx_edges(G, pos, edge_color="gray")
    plt.title(title)
    plt.savefig(f"../results/{title.replace(' ', '_')}.png")
    plt.close()

def plot_lifetime(leach, heed, geo):
    plt.figure()
    plt.plot(leach, label="LEACH")
    plt.plot(heed, label="HEED")
    plt.plot(geo, label="GEO")
    plt.xlabel("Rounds")
    plt.ylabel("Alive Nodes")
    plt.legend()
    plt.title("Network Lifetime Comparison")
    plt.savefig("../results/lifetime_comparison.png")
    plt.close()

