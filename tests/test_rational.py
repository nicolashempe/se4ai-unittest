"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
# from rational import Rational


# def test_add():
#     x = Rational(1, 2)
#     y = Rational(1, 4)

#     result = x.add(y)

#     assert result.numerator == 3
#     assert result.denominator == 4

import pytest
from rational import IllegalRationalError, Rational


# Constructor
@pytest.mark.parametrize("n, d, expected_n, expected_d", [
    (1, 2, 1, 2),
    (2, 4, 1, 2),
    (-3, 4, -3, 4),
    (2, -4, -1, 2),
    (-2, -4, 1, 2),
    (0, 5, 0, 1),
    (0, -5, 0, 1),
    (10, 2, 5, 1),
])
def test_constructor(n, d, expected_n, expected_d):
    r = Rational(n, d)

    assert r.numerator == expected_n
    assert r.denominator == expected_d


def test_default_constructor():
    r = Rational()

    assert r.numerator == 0
    assert r.denominator == 1


def test_whole_number():
    r = Rational(5)

    assert r.numerator == 5
    assert r.denominator == 1


def test_zero_denominator_is_rejected():
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)


@pytest.mark.parametrize("n, d", [
    (1.5, 2),
    (1, 2.5),
    ("1", 2),
    (1, "2"),
])
def test_invalid_types(n, d):
    with pytest.raises(TypeError):
        Rational(n, d)


# Addition
@pytest.mark.parametrize("x, y, expected", [
    (Rational(1, 2), Rational(1, 4), (3, 4)),
    (Rational(1, 2), Rational(1, 2), (1, 1)),
    (Rational(1, 2), Rational(-1, 2), (0, 1)),
    (Rational(-1, 2), Rational(-1, 4), (-3, 4)),
    (Rational(1, 2), Rational(0), (1, 2)),
])
def test_add(x, y, expected):
    result = x.add(y)

    assert (result.numerator, result.denominator) == expected


# Subtraction
@pytest.mark.parametrize("x, y, expected", [
    (Rational(3, 4), Rational(1, 2), (1, 4)),
    (Rational(1, 4), Rational(3, 4), (-1, 2)),
    (Rational(1, 2), Rational(1, 2), (0, 1)),
    (Rational(1, 2), Rational(-1, 2), (1, 1)),
    (Rational(1, 2), Rational(0), (1, 2)),
])
def test_subtract(x, y, expected):
    result = x.subtract(y)

    assert (result.numerator, result.denominator) == expected


# Multiplication
@pytest.mark.parametrize("x, y, expected", [
    (Rational(1, 2), Rational(1, 4), (1, 8)),
    (Rational(2, 3), Rational(3, 4), (1, 2)),
    (Rational(-1, 2), Rational(2), (-1, 1)),
    (Rational(-1, 2), Rational(-2), (1, 1)),
    (Rational(1, 2), Rational(0), (0, 1)),
])
def test_multiply(x, y, expected):
    result = x.multiply(y)

    assert (result.numerator, result.denominator) == expected


# Division
@pytest.mark.parametrize("x, y, expected", [
    (Rational(1, 2), Rational(3, 4), (2, 3)),
    (Rational(1, 2), Rational(1, 2), (1, 1)),
    (Rational(1, 2), Rational(-1, 4), (-2, 1)),
    (Rational(-1, 2), Rational(-1, 4), (2, 1)),
    (Rational(0), Rational(1, 2), (0, 1)),
])
def test_divide(x, y, expected):
    result = x.divide(y)

    assert (result.numerator, result.denominator) == expected


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        Rational(1, 2).divide(Rational(0))


# Equality
@pytest.mark.parametrize("x, y, expected", [
    (Rational(1, 2), Rational(1, 3), False),
    (Rational(1, 2), Rational(2, 4), True),
    (Rational(1, 2), Rational(3, 4), False),
    (Rational(-1, 2), Rational(1, -2), True),
    (Rational(0, 5), Rational(0), True),
    (Rational(5), Rational(10, 2), True),
    (Rational(1, 2), 0.5, False),
    (Rational(5), 5, False),
    (Rational(1, 2), "1/2", False),
])
def test_eq(x, y, expected):
    assert (x == y) is expected


# String representation
@pytest.mark.parametrize("n, d, expected", [
    (1, 2, "1/2"),
    (-3, 4, "-3/4"),
    (2, -4, "-1/2"),
    (2, 4, "1/2"),
    (5, 1, "5"),
    (0, 4, "0"),
    (-2, 1, "-2"),
])
def test_str(n, d, expected):
    assert str(Rational(n, d)) == expected


# Arithmetic operations must return new objects
@pytest.mark.parametrize("method", [
    "add",
    "subtract",
    "multiply",
    "divide",
])
def test_arithmetic_does_not_modify_original(method):
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = getattr(x, method)(y)

    assert isinstance(result, Rational)
    assert result is not x
    assert result is not y

    assert x.numerator == 1
    assert x.denominator == 2
    assert y.numerator == 1
    assert y.denominator == 4