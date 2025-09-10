#!/usr/bin/env python
"""A simple script with a divide function."""


def divide(a, b):
    """
    Divides two numbers.

    Args:
        a: The numerator.
        b: The denominator.

    Returns:
        The result of the division, or None if the denominator is 0.
    """
    if b == 0:
        return None
    return a / b


if __name__ == '__main__':
    # Test cases
    print("10 / 2 =", divide(10, 2))
    print("10 / 0 =", divide(10, 0))
    print("0 / 10 =", divide(0, 10))
    print("-10 / 2 =", divide(-10, 2))
    print("10 / -2 =", divide(10, -2))
