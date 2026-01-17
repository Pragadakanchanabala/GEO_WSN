from energy_model import tx_energy, rx_energy
from metrics import compute_graph_metrics
from visualization import plot_cluster_heads

def simulate(G, protocol, pos, name, rounds=500, visualize=True):
    alive = []

    for r in range(rounds):
        print(f"\n{name} — ROUND {r}")
        alive.append(len(G.nodes()))

        metrics = compute_graph_metrics(G)

        if protocol.__code__.co_argcount == 2:
            chs = protocol(G, metrics)
        else:
            chs = protocol(G)

        print("Graph Metrics:")
        print(f"  Avg Degree        : {metrics['avg_degree']:.2f}")
        print(f"  Avg Path Length   : {metrics['avg_path_length']:.2f}")
        print(f"  Clustering Coeff. : {metrics['clustering']:.2f}")
        print(f"  Network Density   : {metrics['density']:.3f}")
        print(f"  Wiener Index      : {metrics['wiener']:.2f}")

        if visualize:
            plot_cluster_heads(G, pos, chs, f"{name} — Round {r}")

        for ch in chs:
            for nbr in list(G.neighbors(ch)):
                d = G[ch][nbr]['distance']
                G.nodes[ch]['energy'] -= tx_energy(d)
                G.nodes[nbr]['energy'] -= rx_energy()

        dead = [n for n in G.nodes() if G.nodes[n]['energy'] <= 0]
        if dead:
            print("Dead Nodes:", dead)
        G.remove_nodes_from(dead)

    return alive
