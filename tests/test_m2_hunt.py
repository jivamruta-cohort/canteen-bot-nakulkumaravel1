"""Mission 2's official tests. They run on your pull request."""

from hours import is_open


def test_the_canteen_is_open_at_nine():
    assert is_open(9)


def test_the_canteen_is_closed_at_five():
    assert not is_open(17)
