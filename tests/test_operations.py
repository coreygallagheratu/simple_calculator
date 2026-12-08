import pytest

from src.operations import add

def test_add_positive_numbers():
    assert add(1, 2) == 3

def test_add_negative_numbers():
    assert add(-1, -2) == -3

def test_add_zeros():
    assert add(0, 0) == 0

def test_add_positive_and_negative_numbers():
    assert add(-1, 2) == 1

def test_add_floats():
    assert add(1.1, 2.2) == pytest.approx(3.3)

