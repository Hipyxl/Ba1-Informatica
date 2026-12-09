# Hier zet je de testcode voor opgave 2.7

# TODO: Importeer de te testen functies uit jouw opgave 2.7 module
from ..ggd import ggd

def test_ggd():
    assert(ggd(6, 4)) == 2
    assert(ggd(4, 6)) == 2
    assert(ggd(27,30)) == 3
    assert(ggd(100, 40)) == 20
    pass
