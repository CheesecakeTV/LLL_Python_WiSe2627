

# 1. Generators
Implementiere UND TESTE folgende Generators.
Tipp: Oft kannst du bereits implementierte Generator nutzen, um einen neuen zu erstellen.

1. `blinker()`: Gibt abwechselnd `True` und `False` zurück.
2. `count(initial: int = 0, amount: int = 1)`: Zählt durchgehend hoch. `initial` ist die erste zurückgegebene Zahl, welche nach jedem Aufruf um `amount` erhöht wird.
3. `fib()`: Gibt die Werte der Fibonacci-Folge zurück.
4. `geradeZahlen()`: Äquivalent zu `count(0, 2)`.
5. `zahlenfolge()`: Zählt von 0 bis 1, danach von 0 bis 2, danach 0 bis 3, usw.: `0 1 0 1 2 0 1 2 3 0 1 2 3 4...`.
6. `begrenzen(mein_iterable: Iterable, max_val: int)`: Gibt die Werte des übergebenen Iterables zurück. Übersteigt ein Rückgabewert `max_val`, wird der Generator beendet.
7. `primzahlen()`: Gibt alle Primzahlen zurück.

# 2. Funktionen als Objekte, Generators
In dieser Übung implementierst du einige bereits vorhandene Funktionen nochmal.
Du darfst natürlich die jeweils nachprogrammierte Funktion nicht nutzen, sonst wäre die ganze Sache ziemlich witzlos.

1. Implementiere `mapGen(f: Callable, obj: Iterable) -> Generator[Any, None, None]`, die genau das Gleiche macht wie `map`.
2. Implementiere `filterGen(f: Callable, obj: Iterable) -> Generator[Any, None, None]`, die genau das Gleiche macht wie `filter`.
3. Implementiere `enumerateGen`, die genau das Gleiche macht wie rate mal.
4. Implementiere `zipGen`.

# 3. Decorators
Implementiere UND TESTE folgende Decorator.\
Wichtig: Denke dabei daran, dass viele Funktionen sowohl Parameter, als auch Rückgaben haben.
1. Bei jedem Funktionsaufruf wird ausgegeben, dass eine Funktion aufgerufen wird.
2. Bei jedem Funktionsaufruf wird ausgegeben, wie oft diese Funktion bisher aufgerufen wurde.
3. Dekorierte Funktionen machen gar nichts mehr. Es wird kein Fehler ausgelöst und auch nichts zurückgegeben.
4. Bei jedem Funktionsaufruf wird die Rückgabe des VORHERIGEN Aufrufs zurückgegeben. Beim ersten Aufruf wird `None` zurückgegeben.
5. Jede Funktion wird in einer gemeinsamen, globalen Liste abgelegt. Der Funktionsaufruf wird nicht beeinflusst.
6. Der Funktionsaufruf wird durch try...except vor einer Art Fehler geschützt. Die Art der Exception und Standard-Rückgabe (default) wird beim Nutzen des Decorators festgelegt:
```py
@handleException(ZeroDivisionError, default=None)
def foo(...):
    ...
```

# X. Rekursion mit Generators
Implementiere folgenden Generator:
```py
def erzeuge_permutationen(text: str, anzahl_zeichen: str) -> Generator[str]:
    ...
```
Der Generator gibt alle möglichen Kombinationen der Zeichen aus `text` zurück.

Die Rückgaben müssen nicht sortiert sein, aber jede Kombination muss genau einmal vorkommen.

Beispiel mit `text="ABCD", anzahl_zeichen=2`:
```
AA
AB
AC
AD
BA
BB
BC
BD
CA
CB
CC
CD
DA
DB
DC
DD
```
Beispiel mit `text="AB", anzahl_zeichen=4`:
```
AAA
AAB
ABA
ABB
BAA
BAB
BBA
BBB
```
Tipp: Die Übung ist einfacher, wenn du (mindestens eine) weitere Funktionen hinzufügst.

