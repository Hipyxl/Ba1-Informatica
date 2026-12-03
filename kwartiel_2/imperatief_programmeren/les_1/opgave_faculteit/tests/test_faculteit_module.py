# tests/test_faculteit_module.py
from faculteit import faculteit

def test_faculteit() -> None:
    assert faculteit(0) == 1
    assert faculteit(1) == 1
    assert faculteit(2) == 2
    assert faculteit(3) == 6
def test_0_faculteit() -> None:
    assert faculteit(4) == 24