import pytest
from grid import Grid, Point

def test_grid_empty_raises():
    with pytest.raises(ValueError, match="Empty grid"):
        Grid([])

def test_grid_invalid_char_raises_with_coordinates():
    lines = ["@-A", "|a+", "x  "]
    with pytest.raises(ValueError) as exc:
        Grid(lines)
    msg = str(exc.value)
    assert "Invalid character 'a'" in msg
    assert "row 1" in msg
    assert "col 1" in msg

def test_get_returns_chars_and_respects_bounds():
    g = Grid([
        " @-A",
        "x-B-+",
        "  |",
    ])
    # in-bounds
    assert g.get(Point(0, 1)) == "@"
    assert g.get(Point(0, 2)) == "-"
    assert g.get(Point(1, 0)) == "x"
    assert g.get(Point(2, 2)) == "|"

    # out-of-bounds
    assert g.get(Point(-1, 0)) is None
    assert g.get(Point(0, -1)) is None
    assert g.get(Point(0, 100)) is None
    assert g.get(Point(100, 0)) is None
    assert g.get(Point(2, 5)) is None

def test_find_all_none_returns_empty_list():
    g = Grid(["@-A", "| +", "x|+"])
    assert g.find_all("Z") == []

def test_find_all_single_and_multiple():
    g = Grid([
        "@-A-@",
        "| + |",
        "x|+x+",
    ])
    at_points = g.find_all("@")
    assert at_points == [Point(0, 0), Point(0, 4)]

    x_points = g.find_all("x")
    assert x_points == [Point(2, 0), Point(2, 3)]