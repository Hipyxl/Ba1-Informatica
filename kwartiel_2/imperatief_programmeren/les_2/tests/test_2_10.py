# Testcode voor opgave 2.10

from random import randint

# TODO: Importeer hier de nodige functie uit jouw opgave 2.10 module
from ..quick_sort import quick_sort

def _generate_big_list(size: int) -> list[int]:
    """Genereert een grote lijst met willekeurige gehele getallen voor testdoeleinden.

    Args:
        size (int): Het aantal elementen in de lijst.

    Returns:
        list[int]: Een lijst met willekeurige gehele getallen.
    """

    return [randint(-1000, 1000) for _ in range(size)]


def test_quick_sort() -> None:
    """Test function for the function `quick_sort`."""
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([2, 1]) == [1, 2]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, 3, 8, 1, 2, 7]) == [
        1,
        2,
        3,
        5,
        7,
        8,
    ]
    assert quick_sort([10, -1, 2, 0, 5]) == [
        -1,
        0,
        2,
        5,
        10,
    ]
    assert quick_sort([1, 2, 2, 1, 3]) == [1, 1, 2, 2, 3]
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    # Test met een grote lijst
    big_list = _generate_big_list(1000)
    assert quick_sort(big_list) == sorted(big_list)
    # Test met een nog grotere lijst
    big_list = _generate_big_list(10000)
    assert quick_sort(big_list) == sorted(big_list)
