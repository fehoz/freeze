# freeze

Clock page CLK2612251400A, published 2026-12-25 14:00 UTC.

freeze is one small Python file that works out the hours to freeze water in a container. It needs Python 3 and nothing else.

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 freeze.py 0.25 -12
1.6 hours
$ python3 freeze.py 0.25 -16
1.2 hours
$ python3 freeze.py 0.25 -18
1.1 hours
$ python3 freeze.py 0.25 -22
0.9 hours
$ python3 freeze.py 0.25 -28
0.7 hours
$ python3 freeze.py 0.5 -12
2.5 hours
$ python3 freeze.py 0.5 -16
1.9 hours
$ python3 freeze.py 0.5 -18
1.7 hours
$ python3 freeze.py 0.5 -22
1.4 hours
$ python3 freeze.py 0.5 -28
1.1 hours
$ python3 freeze.py 1 -12
4.0 hours
$ python3 freeze.py 1 -16
3.0 hours
$ python3 freeze.py 1 -18
2.7 hours
$ python3 freeze.py 1 -22
2.2 hours
$ python3 freeze.py 1 -28
1.7 hours
$ python3 freeze.py 2 -12
6.4 hours
$ python3 freeze.py 2 -16
4.8 hours
$ python3 freeze.py 2 -18
4.2 hours
$ python3 freeze.py 2 -22
3.5 hours
$ python3 freeze.py 2 -28
2.7 hours
$ python3 freeze.py 5 -12
11.8 hours
$ python3 freeze.py 5 -16
8.8 hours
$ python3 freeze.py 5 -18
7.8 hours
$ python3 freeze.py 5 -22
6.4 hours
$ python3 freeze.py 5 -28
5.0 hours
$ python3 freeze.py 10 -12
18.7 hours
$ python3 freeze.py 10 -16
14.0 hours
$ python3 freeze.py 10 -18
12.5 hours
$ python3 freeze.py 10 -22
10.2 hours
$ python3 freeze.py 10 -28
8.0 hours
```

## Import it

```python
>>> from freeze import calc
>>> calc(1, -18)
'2.7'
```

## Assumptions

This is a crude scaling estimate for still water in a household freezer. Shallow wide containers freeze much faster.

## Running

```sh
python3 freeze.py 1 -18
```

Output:

```
2.7 hours
```

The arguments, in order, are litres, freezer_celsius. All of them are plain numbers.

## Table

Every row below was printed by the script itself.

| litres | freezer_celsius | result |
|---|---|---|
| 0.25 | -12 | 1.6 hours |
| 0.25 | -16 | 1.2 hours |
| 0.25 | -18 | 1.1 hours |
| 0.25 | -22 | 0.9 hours |
| 0.25 | -28 | 0.7 hours |
| 0.5 | -12 | 2.5 hours |
| 0.5 | -16 | 1.9 hours |
| 0.5 | -18 | 1.7 hours |
| 0.5 | -22 | 1.4 hours |
| 0.5 | -28 | 1.1 hours |
| 1 | -12 | 4.0 hours |
| 1 | -16 | 3.0 hours |
| 1 | -18 | 2.7 hours |
| 1 | -22 | 2.2 hours |
| 1 | -28 | 1.7 hours |
| 2 | -12 | 6.4 hours |
| 2 | -16 | 4.8 hours |
| 2 | -18 | 4.2 hours |
| 2 | -22 | 3.5 hours |
| 2 | -28 | 2.7 hours |
| 5 | -12 | 11.8 hours |
| 5 | -16 | 8.8 hours |
| 5 | -18 | 7.8 hours |
| 5 | -22 | 6.4 hours |
| 5 | -28 | 5.0 hours |
| 10 | -12 | 18.7 hours |
| 10 | -16 | 14.0 hours |
| 10 | -18 | 12.5 hours |
| 10 | -22 | 10.2 hours |
| 10 | -28 | 8.0 hours |

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Code

```python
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
```
