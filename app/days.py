"""Closed days of the gate."""

CLOSED = ["01-01", "12-25"]


def closed(day):
    return day in CLOSED
