def ggd(g1, g2):
    if g1 < g2:
        grootste = g2
        kleinste = g1
    else:
        grootste = g1
        kleinste = g2

    if grootste % kleinste == 0:
        return kleinste
    else:
        return ggd(g1, grootste%kleinste)