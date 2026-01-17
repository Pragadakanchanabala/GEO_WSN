def select_ch(G):
    energies = {n: G.nodes[n]['energy'] for n in G.nodes()}
    avg_energy = sum(energies.values()) / len(energies)
    return [n for n, e in energies.items() if e >= avg_energy]
