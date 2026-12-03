# tests/test_faculteit_module.py
from faculteit import faculteit
from pytest import mark

@mark.parametrize('n, expected',
                [(1,1),
                 (2,2),
                 (3,6),
                 (4,24), ])
def test_ggd_mark(n:int,expected:int) -> None:
    assert faculteit(n) == expected
