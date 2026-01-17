E_ELEC = 50e-9
E_AMP = 100e-12
PACKET_SIZE = 10000

def tx_energy(d):
    return E_ELEC * PACKET_SIZE + E_AMP * PACKET_SIZE * (d ** 2)

def rx_energy():
    return E_ELEC * PACKET_SIZE
