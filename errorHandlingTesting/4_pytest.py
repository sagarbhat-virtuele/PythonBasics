from math import sqrt

def add(a, b):
    return a + b

def test_add():
    assert add(3, 4) == 7

def test_sqrt():
    assert sqrt(16) == 4

def test_sqrt_negative():
    import pytest
    with pytest.raises(ValueError):
        sqrt(-1)
