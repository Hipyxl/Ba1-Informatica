# tests/test_faculteit_module.py
import multiset_module
from pytest import mark


#@mark.parametrize('n, expected',[(1,1),(2,2),(3,6),(4,24)])
#def test_ggd_mark(n:int,expected:int) -> None:
#    assert multiset_module.create_empty() == expected

def test_create() -> None:
    assert multiset_module.create_empty() == {}

def test_add() -> None:
    multiset = multiset_module.create_empty()
    assert multiset_module.add(multiset, "a") == {"a": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1,"b": 1}

def test_remove() -> None:
    multiset = multiset_module.create_empty()
    assert multiset_module.add(multiset, "a") == {"a": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 1}
    assert multiset_module.remove(multiset, "b", 1) == {"a": 1}

def test_count() -> None:
    multiset = multiset_module.create_empty()
    assert multiset_module.add(multiset, "a") == {"a": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 2}
    assert multiset_module.count(multiset, "b") == 2

def test_contains() -> None:
    multiset = multiset_module.create_empty()
    assert multiset_module.add(multiset, "a") == {"a": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 1}
    assert multiset_module.contains(multiset, "b") == True
    assert multiset_module.contains(multiset, "c") == False

def test_size() -> None:
    multiset = multiset_module.create_empty()
    assert multiset_module.add(multiset, "a") == {"a": 1}
    assert multiset_module.size(multiset) == 1
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 1}
    assert multiset_module.size(multiset) == 2

def test_elements() -> None:
    multiset = multiset_module.create_empty()
    assert multiset_module.add(multiset, "a") == {"a": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 2}
    assert multiset_module.elements(multiset) == ["a","b"]

def test_most_common() -> None:
    multiset = multiset_module.create_empty()
    assert multiset_module.add(multiset, "a") == {"a": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 1}
    assert multiset_module.add(multiset, "b") == {"a": 1, "b": 2}
    assert multiset_module.add(multiset, "a") == {"a": 2, "b": 2}
    assert multiset_module.add(multiset, "b") == {"a": 2, "b": 3}
    assert multiset_module.add(multiset, "c") == {"a": 2, "b": 3, "c": 1}
    assert multiset_module.most_common(multiset, 1) == ["b"]
    assert multiset_module.most_common(multiset, 2) == ["b", "a"]
    assert multiset_module.most_common(multiset, 3) == ["b", "a", "c"]