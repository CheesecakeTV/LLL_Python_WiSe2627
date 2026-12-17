
_BIS_EXKLUSIVE = 1000   # Teste alle Zahlen bis exklusive dieser hier

# Erstmal alle Zahlen als Primzahl annehmen
istPrim = [True] * (_BIS_EXKLUSIVE + 1)

# 0 und 1 ausschließen, dann entspricht der Listen-Index der jeweiligen Zahl
istPrim[0] = False
istPrim[1] = False

zahl = 1
while True:

    # Nächste Primzahl finden
    while zahl < _BIS_EXKLUSIVE and not istPrim[zahl]:
        zahl += 1

    # Schauen, ob wir schon fertig sind
    if zahl >= _BIS_EXKLUSIVE:
        print("Ende!")
        exit()

    print("Primzahl:", zahl)

    # Alle Vielfachen der Zahl als "keine Primzahl" markieren
    markierer = zahl * 2
    while markierer <= _BIS_EXKLUSIVE:
        istPrim[markierer] = False
        markierer += zahl

    zahl += 1

