# Hier zet je de testcode voor code_2_6_a.py

# TODO: Importeer de te testen functie uit jouw opgave 2.6a module
from ..fibonacci import fibonacci

def test_fib() -> None:
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(3) == 2
    assert fibonacci(4) == 3
    assert fibonacci(6) == 8
    assert fibonacci(7) == 13
    pass
