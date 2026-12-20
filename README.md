# TestTaschenrechner

Kleine Python-Bibliothek mit den Grundrechenarten **Addieren** und **Subtrahieren**
(`rechner.py`: `addieren(a, b)` und `subtrahieren(a, b)`). Automatische Tests liegen
in `tests/test_rechner.py` (pytest). Es gibt keine Oberfläche und keinen Server.

## Voraussetzungen

- Python 3 (`py --version` bzw. `python3 --version`). Getestet mit Python 3.13; es werden nur Standardsprachmittel verwendet, jedes aktuelle Python 3 genügt.
- pytest (nur für die Tests). Prüfen: `py -m pytest --version`

## Installation

```powershell
py -m pip install pytest
```

Für `rechner.py` selbst ist keine Installation und keine Konfiguration nötig.

## Start / Einstiegspunkt

Es gibt kein Startprogramm; `rechner.py` wird im Projektverzeichnis importiert:

```powershell
py -c "from rechner import addieren, subtrahieren; print(addieren(2, 3), subtrahieren(5, 3))"
```

Erwartete Ausgabe: `5 2` (so unter Linux mit `python3` geprüft).

## Tests

Im Projektverzeichnis:

```powershell
py -m pytest
```

Erfolgreich ist der Lauf, wenn pytest am Ende `passed` meldet (alle Tests grün, keine `failed`/`error`).
Hinweis: In der Umgebung, in der diese Dokumentation erstellt wurde, war pytest nicht installiert;
der pytest-Lauf selbst wurde dort daher **nicht** ausgeführt. Nur der Start-Befehl oben wurde geprüft.

## Kurzer manueller Test

```powershell
py -c "from rechner import *; print(addieren(-2, 3), subtrahieren(3, 5), addieren(0.5, 0.25))"
```

Erwartet: `1 -2 0.75`.

## Daten und Konfiguration

Es werden keine Daten gespeichert und keine Konfigurationsdateien benutzt; ein Zurücksetzen ist nicht nötig.
(pytest legt ggf. `.pytest_cache/` und `__pycache__/` an; diese Ordner können gefahrlos gelöscht werden.)

## Bekannte Einschränkungen

- Nur Addieren und Subtrahieren; Multiplikation, Division usw. sind nicht implementiert.
- Keine Kommandozeile, keine grafische Oberfläche.
- Keine Eingabeprüfung: Die Funktionen verwenden einfach `+` und `-` (Zahlen, aber auch z. B. Strings bei `addieren`). Gleitkommazahlen unterliegen üblichen Rundungsfehlern (`0.1 + 0.2`).
- Die Datei `README` (ohne Endung) enthält nur einen Platzhalter; maßgeblich ist diese `README.md`.
