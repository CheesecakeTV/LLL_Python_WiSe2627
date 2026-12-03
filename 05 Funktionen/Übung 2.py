import datetime

_nutzername = "Eric"
_passwort = "Passwort"
_alter = 25

def getEingabe(text: str) -> str:   # Aktion
    return input(text).strip()  # Implizite Eingabe

def gibAus(text: str) -> None:  # Aktion
    print(text) # Implizite Ausgabe

def gibNutzernamenAus(nutzername: str = _nutzername) -> None:    # Aktion
    print(nutzername)  # Implizite Ausgabe, (Implizite Eingabe)

def login(passwort: str = _passwort) -> bool:   # Aktion
    return getEingabe("Bitte Passwort eingeben ") == passwort   # Aktion aufgerufen

def vermuteGeburtsjahr(alter: int = _alter, jahrJetzt: int = datetime.datetime.now().year) -> int:     # Aktion
    return jahrJetzt - alter # (implizite Eingabe)

def istNutzerGeborenVor(jahr: int, jahrJetzt: int = datetime.datetime.now().year) -> bool:     # Kalkulation
    return vermuteGeburtsjahr(_alter, jahrJetzt) < jahr    # (Aktion aufgerufen)
