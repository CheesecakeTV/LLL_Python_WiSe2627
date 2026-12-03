

def fkt(n: int):
    # Rekursionsverankerung
    if n == 0:
        return

    # Rekursionsschritt
    print(n)
    fkt(n - 1)

fkt(10)

