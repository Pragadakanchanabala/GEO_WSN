import copy
from generate_network import create_wsn
from visualization import plot_network, plot_energy, plot_lifetime
from simulator import simulate
from lifetime_metrics import lifetime_metrics

from protocols.leach import select_ch as leach
from protocols.heed import select_ch as heed
from protocols.geo import select_ch as geo

# INITIAL NETWORK
"""G1, pos = create_wsn()
G2, _ = create_wsn()
G3, _ = create_wsn()"""

G, pos = create_wsn()
G1 = copy.deepcopy(G)
G2 = copy.deepcopy(G)
G3 = copy.deepcopy(G)


plot_network(G1, pos, "Initial WSN Topology")
plot_energy(G1, pos, "Initial Energy Distribution")

print("\n===== RUNNING LEACH =====")
leach_alive = simulate(G1, leach, pos, "LEACH", rounds=200, visualize=False)

print("\n===== RUNNING HEED =====")
heed_alive  = simulate(G2, heed,  pos, "HEED",  rounds=200, visualize=False)

print("\n===== RUNNING GEO (PROPOSED) =====")
geo_alive   = simulate(G3, geo,   pos, "GEO",   rounds=200, visualize=False)


print("\nLifetime Metrics:")
print("LEACH:", lifetime_metrics(leach_alive))
print("HEED :", lifetime_metrics(heed_alive))
print("GEO  :", lifetime_metrics(geo_alive))

plot_lifetime(leach_alive, heed_alive, geo_alive)
