
# 1. Grundlegendes arbeiten mit Listen
Folgendes sei deine Einkaufsliste:
```py
einkaufsliste = ["Apfel", "Brot", "Milch"]
```
Jeder Übungsteil ERWEITERT das Skript nur.
__Vorherige Zeilen sollen in folgenden Teilen nicht verändert werden.__

1. Füge "Banane" und "Käse" hinzu.
2. Sortiere die Liste alphabetisch
3. Falls "Gurken" noch nicht in der Liste ist (im Code prüfen!), füge es hinzu.
4. Gib aus, wie lang die Liste ist
5. Dein Partner wünscht sich auch noch Dinge, die du in dein Skript kopierst:
```py
wuensche = ["Pfirsich", "Ananas", "Schokolade"]
```
Füge die Wünsche deiner Liste hinzu.

6. Lösche das letzte Element deiner Liste.
7. Gib die komplette Liste aus.

# Alternative zu 1.
Eine Möglichkeit Primzahlen zu bestimmen ist, die Vielfachen bekannter Primzahlen "auszusortieren".

Beispiel: 
2 ist eine Primzahl, also sind 4, 6, 8, 10, 12, ... keine Primzahlen.\
3 ist eine Primzahl, also sind 6, 9, 12, 15, 17, ... keine Primzahlen.\
Diese Zahlen werden alle entsprechend markiert.

Um dann die nächste Primzahl zu finden, wählt man einfach die nächste nicht-markierte Zahl:\
Nach 3 ist die nächste unmarkierte Zahl 5, also ist sie eine Primzahl.

Nutze diese Methode, um alle Primzahlen kleiner als 1000 zu bestimmen.

# 2. Mutable (Veränderbare) Objekte
Sieh dir den jeweiligen Codeausschnitt an und ermittle, was dabei auf der Konsole ausgegeben wird.

**ERST DANACH**, führe den jeweiligen Ausschnitt aus, um deine Antwort zu überprüfen.
Finde eine Begründung, warum diese Ausgabe entsteht.

1. 
```py
x = [1]
y = x
y.append(2)

print(x)
```

2.
```py
x = [1]
y = x
y = [2]

print(x)
print(y)
```

3. 
```py
def foo(dieListe: list):
    dieListe.append(2)
    print(dieListe)

x = [1]
foo(x)
print(x)
```

4. (Ein wirklich sehr, sehr häufiger Anfängerfehler)
```py
def foo(dieListe: list):
    dieListe.append(2)
    print(dieListe)

x = [1]
x = foo(x)
print(x)
```

5. 
```py
def foo(dieListe: list = [1]):
    dieListe.append(2)
    print(dieListe)

foo()
foo()
foo()
```

6.
```py
x = [[1]] * 5
print(x)

x[0][0] = 2 # Verändere das 0. Element der 0. Liste
print(x)
```

7. (Knobelaufgabe)
```py
x = [[1]] * 5
print(x)

y = x.copy()

y[0][0] = 2 # Hier wird y verändert!
print(x)
```

# Z. Praxisbeispiel

Hinweis: Es genügt, die jeweilige Lösung auf die Konsole auszugeben.
Sie muss nicht "für das Programm lesbar" zurückgegeben werden.

Zwei elektrische Widerstände lassen sich durch Parallelschaltung zu einem neuen Widerstand kombinieren.

Der Wert des erzeugten Widerstands lässt sich aus den Einzelwerten berechnen:
$R_{Neu} = \frac{R_1 R_2}{R_1 + R_2}$.

Widerstandswerte können in diesem Zusammenhang nicht negativ sein.

(u.A.) Folgende Widerstandswerte können günstig gekauft werden:
```py
widerstande = [10, 20, 33, 50, 66, 75, 100, 120, 150, 180, 200, 220, 240, 270, 330, 500, 660, 1000, 3300, 5000, 10000]
```

Tipp: Tuple sind deutlich effizienter __zu erstellen__ als Listen.
Erstellst/kopierst du also viele Listen, die du nicht verändern musst, nimm lieber Tuples.

1. Erstelle ein Skript, mit welchem man für irgendeinen Widerstandswert die beste Kombination aus 2 Widerständen ermitteln kann.
Beste Kombination bedeutet, dass der erzeugte Wert so wenig wie möglich vom gewünschten Wert abweicht.
2. Statt nur 2 Widerstände zu Berücksichtigen, sollen bis zu N Widerstände je Kombination erlaubt sein.
Die beste Lösung ist unabhängig von der Anzahl an Widerständen, also ist z.B. die Lösung mit 2 Widerständen näher dran, wird auch nur diese Kombination ausgegeben.
3. Der entstehende Widerstandswert ist unabhängig von der Reihenfolge. Also die Kombination `(10, 20, 33)` ergibt den gleichen Wert wie `(20, 10, 33)`.
Nutze das aus, um dein Skript zu optimieren, falls du es noch nicht getan hast.

### Kontrollergebnisse (Es kann noch weitere Kombinationen für die gleichen Widerstandswerte geben):
Die besten 2er-Kombinationen für 8 Ohm sind:
1. 10, 33, ergeben kombiniert ca. 7.67 Ohm
2. 10, 50, ergeben kombiniert ca. 8.33 Ohm

Diese 3er-Kombination erzeugt genau 11 Ohm: 33, 33, 33\
Es gibt auch eine 5er-Kombination, die 11 Ohm genau erzeugen kann: 

Einige Ergebnisse zu 5er-Kombinationen:
```bash
Gesucht:	10	Gefunden:	10	    Kombination:	10
Gesucht:	11	Gefunden:	11.0	Kombination:	33, 33, 33
Gesucht:	12	Gefunden:	12.0	Kombination:	20, 33, 330
Gesucht:	13	Gefunden:	13.0007	Kombination:	20, 75, 180, 200, 330
Gesucht:	14	Gefunden:	14.002	Kombination:	20, 66, 240, 500, 10000
Gesucht:	15	Gefunden:	15.0	Kombination:	20, 100, 150
Gesucht:	16	Gefunden:	16.0	Kombination:	20, 200, 240, 330, 3300
Gesucht:	17	Gefunden:	17.0015	Kombination:	33, 50, 200, 500, 660
Gesucht:	18	Gefunden:	18.0	Kombination:	20, 180
Gesucht:	19	Gefunden:	18.9983	Kombination:	33, 75, 200, 500, 500
Gesucht:	20	Gefunden:	20	    Kombination:	20
Gesucht:	21	Gefunden:	20.9973	Kombination:	33, 150, 180, 200, 10000
Gesucht:	22	Gefunden:	22.0	Kombination:	33, 66
Gesucht:	23	Gefunden:	23.001	Kombination:	33, 200, 240, 270, 3300
Gesucht:	24	Gefunden:	24.0	Kombination:	50, 75, 120
```


Wer sich mit Elektrotechnik auskennt, darf natürlich gerne auch mit Leitwerten statt Widerstandswerten arbeiten und so viele Multiplikationen einsparen.

