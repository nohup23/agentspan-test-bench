"""Tests for calculator.core."""
import pytest
from calculator.core import add, subtract, multiply, divide, average


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 100) == 0
    assert multiply(-2, 3) == -6


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_average_empty():
    with pytest.raises(ValueError):
        average([])



def test_average_non_empty():
    """Regression test for issue #1: average() off-by-one error."""
    assert average([1, 2, 3, 4, 5]) == 3.0
    assert average([10, 20, 30]) == 20.0
    assert average([5]) == 5.0
    assert average([2, 4]) == 3.0
