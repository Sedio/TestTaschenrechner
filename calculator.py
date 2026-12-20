"""Einfacher Taschenrechner: Multiplikation und Division."""

import sys


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Division durch null ist nicht definiert")
    return a / b


OPERATIONS = {
    "*": multiply,
    "/": divide,
}


def calculate(a, operator, b):
    if operator not in OPERATIONS:
        raise ValueError(f"Unbekannter Operator: {operator}")
    return OPERATIONS[operator](a, b)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3:
        print("Verwendung: python calculator.py <zahl> <operator: * oder /> <zahl>")
        return 2
    try:
        print(calculate(float(argv[0]), argv[1], float(argv[2])))
    except ValueError as error:
        print(f"Fehler: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
