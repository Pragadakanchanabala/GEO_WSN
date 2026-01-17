def select_ch(G, metrics):
    scores = {}
    for n in G.nodes():
        scores[n] = (
            0.6 * G.nodes[n]['energy']
            - 0.3 * metrics['betweenness'][n]
            + 0.1 * metrics['closeness'][n]
        )
    return sorted(scores, key=scores.get, reverse=True)[:max(1, len(G)//10)]
