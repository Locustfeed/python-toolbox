import pytest
from python_toolbox.strings import is_palindrome
from python_toolbox.math_utils import average


def test_palindrome():
    assert is_palindrome("Anita lava la tina")


def test_average():
    assert average([2, 4, 6]) == 4
