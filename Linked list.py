#!/usr/bin/env python3
"""
sorted_linked_list.py


Goal

Read a list of integers from standard input and store them in a *linked list*
(sorted from smallest to largest) using Python's built-in collections.

Design

- Container: `collections.deque` (double-ended queue with linked-list semantics).
- Ordering: Python’s built-in `sorted()` (stable, O(n log n)).
- Input: accepts spaces, commas, or newlines; rejects non-integers with a clear error.

Quick usage (shell)

# Spaces + commas on one line
$ echo "10 4 7 1 3 3, 2" | python sorted_linked_list.py
Linked list (ascending): 1 → 2 → 3 → 3 → 4 → 7 → 10

# Multiple lines
$ printf "5\n9\n-2\n9\n" | python sorted_linked_list.py
Linked list (ascending): -2 → 5 → 9 → 9

# With commas (and spaces)
$ echo "100, 50, 50, 1, 0, -1" | python sorted_linked_list.py
Linked list (ascending): -1 → 0 → 1 → 50 → 50 → 100

# Reading from a file
$ cat numbers.txt | python sorted_linked_list.py
Linked list (ascending): 3 → 8 → 12 → 42

Doctest quickstart

# Run built-in tests embedded in docstrings
$ python -m doctest -v sorted_linked_list.py
"""

from __future__ import annotations

import sys
from collections import deque
from typing import Iterable, List


def parse_ints_from_stdin(stdin: Iterable[str]) -> List[int]:
    """
    Parse integers from stdin, accepting spaces/commas/newlines as separators.

    Parameters

    stdin : Iterable[str]
        Typically `sys.stdin` (an iterable of input lines).

    Returns

    List[int]
        Parsed integers in read order.

    Raises

    ValueError
        If any token is not a valid integer.

    Examples

    Basic whitespace:
    >>> from io import StringIO
    >>> parse_ints_from_stdin(StringIO("1  2   3\\n4"))
    [1, 2, 3, 4]

    Commas are allowed:
    >>> parse_ints_from_stdin(StringIO("10,20, 30 ,40"))
    [10, 20, 30, 40]

    Mixed commas and spaces:
    >>> parse_ints_from_stdin(StringIO("  -2,0  5 ,  5, -10"))
    [-2, 0, 5, 5, -10]

    Empty input is fine (returns empty list):
    >>> parse_ints_from_stdin(StringIO(""))
    []

    Invalid tokens raise ValueError:
    >>> parse_ints_from_stdin(StringIO("1 two 3"))  # doctest: +ELLIPSIS
    Traceback (most recent call last):
    ...
    ValueError: Invalid integer token: 'two'
    """
    tokens: List[str] = []

    # Read line by line so we support large inputs and multiple lines.
    for line in stdin:
        # Normalize commas to spaces, then split on whitespace
        # so both "1,2,3" and "1 2 3" work.
        line = line.replace(",", " ")
        parts = line.split()
        tokens.extend(parts)

    values: List[int] = []
    for t in tokens:
        try:
            values.append(int(t))
        except ValueError as exc:
            # Provide a helpful error message that points to the bad token.
            raise ValueError(f"Invalid integer token: {t!r}") from exc

    return values


def build_sorted_linked_list(values: Iterable[int]) -> deque[int]:
    """
    Build a *sorted* linked list from the given integers.

    Implementation details

    - Sort with built-in `sorted()` (ascending).
    - Store results in `collections.deque` for linked-list semantics.

    Parameters

    values : Iterable[int]
        Numbers to include.

    Returns

    deque[int]
        A deque containing the integers in ascending order.

    Examples

    >>> build_sorted_linked_list([10, 4, 7, 1, 3, 3, 2])  # doctest: +ELLIPSIS
    deque([1, 2, 3, 3, 4, 7, 10])

    Negative integers and duplicates:
    >>> build_sorted_linked_list([0, -5, -5, 2])
    deque([-5, -5, 0, 2])

    Already sorted input stays sorted:
    >>> build_sorted_linked_list([-3, -1, 0, 2])
    deque([-3, -1, 0, 2])

    Empty list is valid:
    >>> build_sorted_linked_list([])
    deque([])
    """
    return deque(sorted(values))


def format_linked_list(ll: deque[int]) -> str:
    """
    Format the linked list for display.

    Parameters

    ll : deque[int]
        Linked list to format.

    Returns

    str
        Example: "1 → 2 → 3" or "<empty>" if no items.

    Examples
    --------
    Empty linked list:
    >>> format_linked_list(deque([]))
    '<empty>'

    Single element:
    >>> format_linked_list(deque([42]))
    '42'

    Multiple elements:
    >>> format_linked_list(deque([1, 2, 3, 3, 10]))
    '1 → 2 → 3 → 3 → 10'
    """
    if not ll:
        return "<empty>"
    return " → ".join(str(x) for x in ll)


def main() -> None:
    """
    Read ints from stdin, build a sorted linked list, and print it.

    Behavior

    - Empty input is allowed; prints "<empty>".
    - On invalid tokens, prints a helpful error and exits non-zero.

    End-to-end examples (shell)

    Spaces + commas:
    $ echo "100, 50, 50, 1, 0, -1" | python sorted_linked_list.py
    Linked list (ascending): -1 → 0 → 1 → 50 → 50 → 100

    Newlines:
    $ printf "5\\n9\\n-2\\n9\\n" | python sorted_linked_list.py
    Linked list (ascending): -2 → 5 → 9 → 9

    Mixed:
    $ printf "3, 7\\n7  2, 2\\n" | python sorted_linked_list.py
    Linked list (ascending): 2 → 2 → 3 → 7 → 7

    Error case (invalid token):
    $ echo "1 two 3" | python sorted_linked_list.py
    Error: Invalid integer token: 'two'
    """
    try:
        values = parse_ints_from_stdin(sys.stdin)
    except ValueError as e:
        # Consistent, beginner-friendly error reporting:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    linked = build_sorted_linked_list(values)
    print(f"Linked list (ascending): {format_linked_list(linked)}")


if __name__ == "__main__":
    # Tip: run doctests with:
    #   python -m doctest -v sorted_linked_list.py
    main()
