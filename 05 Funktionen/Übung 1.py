"""
1. `pi()`: Gibt `3.14159265359` zurück
2. `durchschnitt(a, b)`: Gibt den durchschnitt der Zahlen a und b zurück.
3. `passwortabfrage(passwort)`: Fordert den Nutzer dazu auf, ein Passwort auf der Konsole einzugeben (ein Versuch). Die Funktion gibt zurück, ob das Passwort korrekt (wie das übergebene Passwort) eingegeben wurde.
4. `umwandeln(wert, zu_type)`: Wandelt `wert` in den übergebenen Typen um. Beispiel: `umwandeln(15, float)` entspricht `float(15)` und gibt `15.0` zurück.
"""
from typing import Any

def pi() -> float:
    return 3.14159265359

def durchschnitt(a: float, b: float) -> float:
    return (a + b) / 2

def passwortabfrage(passwort: str) -> bool:
    return input("Bitte Passwort eingeben: ") == passwort

def umwandeln(wert: Any, zu_type: type) -> Any:
    return zu_type(wert)
