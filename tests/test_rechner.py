import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rechner import addieren, dividieren, multiplizieren, subtrahieren


@pytest.mark.parametrize(
    "a, b, erwartet",
    [(2, 3, 5), (-2, -3, -5), (-2, 3, 1), (0, 0, 0), (0, 5, 5), (7, 0, 7)],
)
def test_addieren_ganzzahlen(a, b, erwartet):
    assert addieren(a, b) == erwartet


def test_addieren_float():
    assert addieren(0.1, 0.2) == pytest.approx(0.3)
    assert addieren(-1.5, 0.5) == pytest.approx(-1.0)


@pytest.mark.parametrize(
    "a, b, erwartet",
    [(5, 3, 2), (3, 5, -2), (-2, -3, 1), (-2, 3, -5), (0, 0, 0), (0, 4, -4), (4, 0, 4)],
)
def test_subtrahieren_ganzzahlen(a, b, erwartet):
    assert subtrahieren(a, b) == erwartet


def test_subtrahieren_float():
    assert subtrahieren(0.3, 0.1) == pytest.approx(0.2)
    assert subtrahieren(-1.5, -0.5) == pytest.approx(-1.0)


@pytest.mark.parametrize(
    "a, b, erwartet",
    [(2, 3, 6), (-2, -3, 6), (-2, 3, -6), (0, 5, 0), (5, 0, 0), (0, 0, 0), (1, 9, 9)],
)
def test_multiplizieren_ganzzahlen(a, b, erwartet):
    assert multiplizieren(a, b) == erwartet


def test_multiplizieren_float():
    assert multiplizieren(0.5, 4) == pytest.approx(2.0)
    assert multiplizieren(-1.5, 2.5) == pytest.approx(-3.75)
    assert multiplizieren(0.0, 3.3) == 0


@pytest.mark.parametrize(
    "a, b, erwartet",
    [(6, 3, 2), (-6, 3, -2), (6, -3, -2), (-6, -3, 2), (0, 5, 0), (1, 4, 0.25)],
)
def test_dividieren(a, b, erwartet):
    assert dividieren(a, b) == pytest.approx(erwartet)


def test_dividieren_float():
    assert dividieren(7.5, 2.5) == pytest.approx(3.0)
    assert dividieren(1, 3) == pytest.approx(0.3333333333)


@pytest.mark.parametrize("a", [1, -1, 0, 2.5])
def test_dividieren_durch_null(a):
    with pytest.raises(ValueError, match="Division durch 0"):
        dividieren(a, 0)
    with pytest.raises(ValueError):
        dividieren(a, 0.0)
