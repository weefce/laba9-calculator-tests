import pytest

from calculator import Calculator


@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-2, 3, 1),
    (0, 0, 0),
])
def test_add(a, b, expected):
    assert Calculator().add(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (5, 2, 2.5),
    (-9, 3, -3),
    (0, 4, 0),
])
def test_divide(a, b, expected):
    assert Calculator().divide(a, b) == expected


@pytest.mark.parametrize("number, expected", [
    (2, True),
    (7, True),
    (9, False),
    (1, False),
    (0, False),
    (-5, False),
])
def test_is_prime_number(number, expected):
    assert Calculator().is_prime_number(number) == expected


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        Calculator().divide(10, 0)