"""Einfacher Taschenrechner."""


def addieren(a, b):
    """Gibt die Summe von a und b zurück."""
    return a + b


def subtrahieren(a, b):
    """Gibt die Differenz a - b zurück."""
    return a - b


def multiplizieren(a, b):
    """Gibt das Produkt von a und b zurück."""
    return a * b


def dividieren(a, b):
    """Gibt den Quotienten a / b zurück.

    Wirft einen ValueError, wenn b gleich 0 ist.
    """
    if b == 0:
        raise ValueError("Division durch 0 ist nicht erlaubt.")
    return a / b
