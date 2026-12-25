# beamer

Clock page CLK2612251930A, published 2026-12-25 19:30 UTC.

Measure the wall before drilling the ceiling mount, because a picture cannot be wider than the plaster.

Here the width of a projected picture from distance and throw ratio is worked out by `beamer.py`, plain Python 3 from top to bottom.

## Sample calls

The `beamer` grid again, as commands you can paste.

```console
$ python3 beamer.py 1 0.5
200 cm wide
$ python3 beamer.py 1 0.8
125 cm wide
$ python3 beamer.py 1 1.2
83 cm wide
$ python3 beamer.py 1 1.5
67 cm wide
$ python3 beamer.py 1 2
50 cm wide
$ python3 beamer.py 1.8 0.5
360 cm wide
$ python3 beamer.py 1.8 0.8
225 cm wide
$ python3 beamer.py 1.8 1.2
150 cm wide
$ python3 beamer.py 1.8 1.5
120 cm wide
$ python3 beamer.py 1.8 2
90 cm wide
$ python3 beamer.py 2.5 0.5
500 cm wide
$ python3 beamer.py 2.5 0.8
312 cm wide
$ python3 beamer.py 2.5 1.2
208 cm wide
$ python3 beamer.py 2.5 1.5
167 cm wide
$ python3 beamer.py 2.5 2
125 cm wide
$ python3 beamer.py 3 0.5
600 cm wide
$ python3 beamer.py 3 0.8
375 cm wide
$ python3 beamer.py 3 1.2
250 cm wide
$ python3 beamer.py 3 1.5
200 cm wide
$ python3 beamer.py 3 2
150 cm wide
$ python3 beamer.py 4 0.5
800 cm wide
$ python3 beamer.py 4 0.8
500 cm wide
$ python3 beamer.py 4 1.2
333 cm wide
$ python3 beamer.py 4 1.5
267 cm wide
$ python3 beamer.py 4 2
200 cm wide
$ python3 beamer.py 5 0.5
1000 cm wide
$ python3 beamer.py 5 0.8
625 cm wide
$ python3 beamer.py 5 1.2
417 cm wide
$ python3 beamer.py 5 1.5
333 cm wide
$ python3 beamer.py 5 2
250 cm wide
```

## Table

A grid of answers produced by running `beamer`.

| distance_m | throw_ratio | beamer says |
|---|---|---|
| 1 | 0.5 | 200 cm wide |
| 1 | 0.8 | 125 cm wide |
| 1 | 1.2 | 83 cm wide |
| 1 | 1.5 | 67 cm wide |
| 1 | 2 | 50 cm wide |
| 1.8 | 0.5 | 360 cm wide |
| 1.8 | 0.8 | 225 cm wide |
| 1.8 | 1.2 | 150 cm wide |
| 1.8 | 1.5 | 120 cm wide |
| 1.8 | 2 | 90 cm wide |
| 2.5 | 0.5 | 500 cm wide |
| 2.5 | 0.8 | 312 cm wide |
| 2.5 | 1.2 | 208 cm wide |
| 2.5 | 1.5 | 167 cm wide |
| 2.5 | 2 | 125 cm wide |
| 3 | 0.5 | 600 cm wide |
| 3 | 0.8 | 375 cm wide |
| 3 | 1.2 | 250 cm wide |
| 3 | 1.5 | 200 cm wide |
| 3 | 2 | 150 cm wide |
| 4 | 0.5 | 800 cm wide |
| 4 | 0.8 | 500 cm wide |
| 4 | 1.2 | 333 cm wide |
| 4 | 1.5 | 267 cm wide |
| 4 | 2 | 200 cm wide |
| 5 | 0.5 | 1000 cm wide |
| 5 | 0.8 | 625 cm wide |
| 5 | 1.2 | 417 cm wide |
| 5 | 1.5 | 333 cm wide |
| 5 | 2 | 250 cm wide |

## As a module

The function behind `beamer` can be called directly:

```python
>>> from beamer import calc
>>> calc(3.0, 0.5)
600
```

## Source

`beamer.py` is short enough to show here:

```python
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
```
## About the numbers

Throw ratio is distance divided by picture width, as printed in projector manuals. Zoom lenses give a range, so try both ends.

## Run it

Try `beamer` with a typical set of inputs:

```sh
python3 beamer.py 3 0.5
```

What `beamer` writes back:

```
600 cm wide
```

Inputs for `beamer` are positional: distance_m, throw_ratio.

## Behaviour

Expect a single line of output from `beamer`. It touches no files and stays offline. Missing or extra inputs end with a usage message, and non numeric text fails with ValueError.

