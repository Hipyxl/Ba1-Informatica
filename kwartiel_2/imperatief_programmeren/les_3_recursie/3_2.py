def som(n, grootste=0, sequentie=[]):
    if grootste == 0:
        grootste = n
    if n <= 0:
        print(sequentie)
    else:
        for i in range(grootste,0,-1):
            if n - i >= 0:
                som(n-i, i, sequentie + [i])

som(4)