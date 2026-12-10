def DNA(n, sequentie=""):
    if n == 0:
        print(sequentie)
    else:
        DNA(n-1, sequentie+"A")
        DNA(n-1, sequentie+"G")
        DNA(n-1, sequentie+"C")
        DNA(n-1, sequentie+"T")
    
DNA(2)