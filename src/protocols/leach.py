import random

def select_ch(G):
    p = 0.1
    return [n for n in G.nodes() if random.random() < p]
