from calculator import add, subtract


def test_add():
    # This test checks that add(2, 3) gives the expected answer, 5.
    assert add(2, 3) == 5


def test_subtract():
    # This test checks that subtract(5, 2) gives the expected answer, 3.
    assert subtract(5, 2) == 3
