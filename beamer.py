#!/usr/bin/env python3
"""beamer: width of a projected picture from distance and throw ratio."""
import sys


def calc(distance_m, throw_ratio):
    """beamer takes distance_m, throw_ratio."""
    return round(distance_m/throw_ratio*100)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: beamer.py distance_m throw_ratio")
    beamer_in = [float(x) for x in sys.argv[1:]]
    print(calc(*beamer_in), "cm wide")
