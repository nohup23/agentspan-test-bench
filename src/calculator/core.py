"""Core arithmetic operations.

This is a tiny library used by the AgentSpan test bench. It contains a
deliberately planted bug in `average()` for the agent to find and fix.
"""


def add(a: float, b: float) -> float:
    """Return a + b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a - b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return a * b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a / b. Raises ZeroDivisionError if b == 0."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def average(numbers: list) -> float:
    """Return the arithmetic mean of a list of numbers.

    Raises ValueError on an empty list.
    """
    if not numbers:
        raise ValueError("cannot average an empty list")
    # BUG: divides by len(numbers) - 1 instead of len(numbers).
    # This is an off-by-one error that produces wrong results.
    return sum(numbers) / (len(numbers) - 1)
