from mycalc import add, average


def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0


def test_average():
    assert average([1, 2, 3]) == 2
    assert average([]) == 0