# Taschenrechner

Kleiner Kommandozeilen-Taschenrechner in Python (`calculator.py`). Er beherrscht
die Multiplikation (`*`) und die Division (`/`) von zwei Zahlen. Die Tests liegen in
`test_calculator.py` (unittest).

## Voraussetzungen

- Python 3.8 oder neuer (getestet mit Python 3.13). Es werden nur Standardbibliotheken
  verwendet; es gibt nichts zu installieren und keine `requirements`-Datei.
- Prüfen: `py --version` bzw. `python --version` (Linux/macOS: `python3 --version`)

## Installation und Start

Keine Installation nötig. Im Projektordner (PowerShell):

```powershell
py calculator.py <zahl> <operator> <zahl>
```

Beispiele:

```powershell
py calculator.py 6 "*" 7     # Ausgabe: 42.0
py calculator.py 8 / 2       # Ausgabe: 4.0
```

Der Operator `*` sollte in Anführungszeichen stehen, damit die Shell ihn nicht
als Platzhalter auslegt. Es gibt keine Weboberfläche und keine Adresse; der
Einstiegspunkt ist `calculator.py`. (Linux/macOS: `python3` statt `py`.)

## Tests

```powershell
py -m unittest
```

Erfolgreich sieht so aus (tatsächlicher Lauf, 12 Tests):

```
............
----------------------------------------------------------------------
Ran 12 tests in 0.000s

OK
```

## Kurzer manueller Test

1. `py calculator.py 6 "*" 7` gibt `42.0` aus.
2. `py calculator.py 8 / 2` gibt `4.0` aus.
3. `py calculator.py 1 / 0` gibt `Fehler: Division durch null ist nicht definiert` aus
   (Exit-Code 1).
4. `py calculator.py 1 + 2` gibt `Fehler: Unbekannter Operator: +` aus (Exit-Code 1).
5. `py calculator.py` ohne Argumente gibt die Verwendungshilfe aus (Exit-Code 2).

## Daten und Konfiguration

Das Programm speichert keine Daten und hat keine Konfiguration. Es gibt nichts
zurückzusetzen.

## Bekannte Einschränkungen

- Nur `*` und `/` sind implementiert. Addition und Subtraktion fehlen.
- Der ursprüngliche Auftrag (#1) nannte `rechner.py` mit `addieren(a, b)` und
  `subtrahieren(a, b)` sowie pytest-Tests in `tests/test_rechner.py`. Diese Dateien
  existieren im integrierten Stand nicht; der Code liegt in `calculator.py`, die
  Tests nutzen unittest statt pytest. Die Dokumentation beschreibt den tatsächlichen Stand.
- Eingaben werden als Gleitkommazahlen gelesen; das Ergebnis ist immer ein `float`.
- Ungültige Zahleneingaben (z. B. `abc`) führen zu einer englischen Fehlermeldung
  von Python (`Fehler: could not convert string to float: 'abc'`).
- Die CLI (`main()`) ist nicht durch Tests abgedeckt.
