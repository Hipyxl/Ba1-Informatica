def faculteit(n: int) -> int:
    '''
    Berekend en returned de faculteit van de gegeven N.

    Parameters:
    n (int): De waarde waarvan we de faculteit berekenen.

    Returns:
    int: De faculteit waarde

    Voorbeelden:
    >>> faculteit(3)
    6
    >>> faculteit(4)
    24
    >>> faculteit(5)
    120
    '''

    faculteit = 1
    for i in range(1, n+1):
        faculteit *= i
    return faculteit

if __name__ == "__main__":
    import doctest
    doctest.testmod()