import calculator
import pytest

def test_add():
    # Test that 2 + 3 equals 5
    assert calculator.add(2, 3) == 5
