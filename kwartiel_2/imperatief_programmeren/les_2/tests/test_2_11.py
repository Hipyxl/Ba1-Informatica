# Testcode voor opgave 2.11

from random import randint

# TODO: Import de te testen functies uit jouw opgave 2.11 module


def test_merge_lists() -> None:
    """Tests the `merge_lists` function"""
    assert merge_lists([1, 3, 5], [2, 4, 6]) == [
        1,
        2,
        3,
        4,
        5,
        6,
    ]
    assert merge_lists([], [2, 4, 6]) == [2, 4, 6]
    assert merge_lists([1, 3, 5], []) == [1, 3, 5]
    assert merge_lists([1, 2, 3], [4, 5, 6]) == [
        1,
        2,
        3,
        4,
        5,
        6,
    ]
    assert merge_lists([4, 5, 6], [1, 2, 3]) == [
        1,
        2,
        3,
        4,
        5,
        6,
    ]
    assert merge_lists([1, 1, 1], [1, 1]) == [1, 1, 1, 1, 1]
    assert merge_lists([], []) == []


def test_merge_sort() -> None:
    """Tests the `merge_sort` function"""
    assert merge_sort([3, 5, 1]) == [1, 3, 5]
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([2, 1]) == [1, 2]
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert merge_sort(
        [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    ) == [1, 1, 2, 3, 3, 4, 5, 5, 5, 6, 9]

    # Test with a large random list
    random_list = [randint(0, 100) for _ in range(100)]
    assert merge_sort(random_list) == sorted(random_list)
