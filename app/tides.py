"""Tide marks at the gate."""

MARKS = {"low": 1, "high": 4}


def mark(name):
    return MARKS.get(name, 0)
