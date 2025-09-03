import pytest
from direction import Direction

@pytest.mark.parametrize("dir", [(-1, 0), (1, 0)])
def test_is_vertical_true(dir: tuple[int, int]):
    d = Direction(dir)
    assert d.is_vertical() is True
    assert d.is_horizontal() is False

@pytest.mark.parametrize("dir", [(0, -1), (0, 1), (1, 1), (0, 0)])
def test_is_vertical_false(dir: tuple[int, int]):
    d = Direction(dir)
    assert d.is_vertical() is False

@pytest.mark.parametrize("dir", [(0, -1), (0, 1)])
def test_is_horizontal_true(dir: tuple[int, int]):
    d = Direction(dir)
    assert d.is_horizontal() is True
    assert d.is_vertical() is False

@pytest.mark.parametrize("dir", [(-1, 0), (1, 0), (1, 1), (0, 0)])
def test_is_horizontal_false(dir: tuple[int, int]):
    d = Direction(dir)
    assert d.is_horizontal() is False

@pytest.mark.parametrize("dir", [(0, -1), (0, 1)])
def test_perpendiculars_from_horizontal(dir: tuple[int, int]):
    d = Direction(dir)
    assert d.perpendiculars() == {(-1, 0), (1, 0)}

def test_each_direction_is_exclusive():
    for vec in Direction.all():
        d = Direction(vec)
        assert d.is_vertical() != d.is_horizontal()