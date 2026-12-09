# Hier zet je de testcode voor code_2_5.py

# TODO: Importeer de te testen functie uit jouw opgave 2.5 module
from ..ackermann import ackermann

def test_ackermann() -> None:
    assert ackermann(1,1) == 3
    pass
