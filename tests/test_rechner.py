import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rechner import addieren, subtrahieren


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
