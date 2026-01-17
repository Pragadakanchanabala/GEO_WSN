def lifetime_metrics(alive):
    n0 = alive[0]

    fnd = next((i for i, a in enumerate(alive) if a < n0), None)
    hnd = next((i for i, a in enumerate(alive) if a <= n0 / 2), None)
    lnd = next((i for i,a in enumerate(alive) if a == 0), None)

    return fnd, hnd, lnd
