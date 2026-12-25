#!/usr/bin/env python3
"""freeze: hours to freeze water in a container."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: litres, freezer_celsius."""
    return round(a**0.67*48/abs(b),1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: freeze.py litres freezer_celsius")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "hours")
