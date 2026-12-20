# TestTaschenrechner

Kleine Python-Bibliothek mit den vier Grundrechenarten (`rechner.py`):
`addieren(a, b)`, `subtrahieren(a, b)`, `multiplizieren(a, b)` und `dividieren(a, b)`.
Division durch 0 löst einen `ValueError` aus. Automatische Tests liegen in
`tests/test_rechner.py` (pytest). Es gibt keine Oberfläche und keinen Server.

## Voraussetzungen

- Python 3 (Prüfen: `py --version` bzw. `python3 --version`). Getestet mit Python 3.13.18; es werden nur Standardsprachmittel verwendet, jedes aktuelle Python 3 genügt.
- pytest (nur für die Tests). Getestet mit pytest 9.2.0. Prüfen: `py -m pytest --version`

## Installation

```powershell
py -m pip install pytest
```

Für `rechner.py` selbst ist keine Installation und keine Konfiguration nötig.

## Start / Einstiegspunkt

Es gibt kein Startprogramm; `rechner.py` wird im Projektverzeichnis importiert:

```powershell
py -c "from rechner import addieren, subtrahieren, multiplizieren, dividieren; print(addieren(2, 3), subtrahieren(5, 3), multiplizieren(4, 2.5), dividieren(7, 2))"
```

Erwartete Ausgabe: `5 2 10.0 3.5` (unter Linux mit `python3` geprüft; unter Windows mit `py` nicht ausgeführt).

## Tests

Im Projektverzeichnis:

```powershell
py -m pytest
```

Erfolgreich ist der Lauf, wenn pytest am Ende `34 passed` meldet (keine `failed`/`error`).
Unter Linux wurde `python3 -m pytest -q` ausgeführt: `34 passed`.

## Kurzer manueller Test

```powershell
py -c "from rechner import *; print(addieren(-2, 3), subtrahieren(3, 5), multiplizieren(-2, 3), dividieren(1, 4))"
```

Erwartet: `1 -2 -6 0.25`.

Division durch 0:

```powershell
py -c "from rechner import dividieren; dividieren(1, 0)"
```

Erwartet: Abbruch mit `ValueError: Division durch 0 ist nicht erlaubt.` (Traceback, Exit-Code 1).

## Daten und Konfiguration

Es werden keine Daten gespeichert und keine Konfigurationsdateien benutzt; ein Zurücksetzen ist nicht nötig.
(pytest legt ggf. `.pytest_cache/` und `__pycache__/` an; diese Ordner können gefahrlos gelöscht werden.)

## Bekannte Einschränkungen

- Nur die vier Grundrechenarten. **Nicht implementiert:** Wurzelberechnung und Logarithmen (Issue #7 / CR-0004); `rechner.py` enthält dafür keine Funktionen. Auch Potenzen o. Ä. fehlen.
- Keine Kommandozeile, keine grafische Oberfläche.
- Keine Eingabeprüfung: Die Funktionen verwenden einfach `+`, `-`, `*`, `/` (Zahlen, aber auch z. B. Strings bei `addieren`). Gleitkommazahlen unterliegen üblichen Rundungsfehlern (`0.1 + 0.2`). `dividieren` liefert immer einen Gleitkommawert.
- Die Datei `README` (ohne Endung) enthält nur einen Platzhalter; maßgeblich ist diese `README.md`.
- Hinweis zum Projektwissen: Ältere Notizen erwähnen `calculator.py`/unittest; diese Dateien existieren im integrierten Stand nicht. Maßgeblich sind `rechner.py` und `tests/test_rechner.py`.
