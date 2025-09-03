from direction import Direction
from grid import Grid, Point
from path_walker import PathWalker

def test_letter_move_not_allowed():
    lines = [
        "   ",
        " A ",
        "   ",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    letter = Point(1, 1)
    assert pw._move_allowed(letter, Direction((0, 1))) is False
    assert pw._move_allowed(letter, Direction((0, -1))) is False
    assert pw._move_allowed(letter, Direction((1, 0))) is False
    assert pw._move_allowed(letter, Direction((-1, 0))) is False

def test_letter_move_allowed():
    lines = [
        "   ",
        " A-",
        "   ",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    letter = Point(1, 1)
    assert pw._move_allowed(letter, Direction((0, 1))) is True
    assert pw._move_allowed(letter, Direction((0, -1))) is False
    assert pw._move_allowed(letter, Direction((1, 0))) is False
    assert pw._move_allowed(letter, Direction((-1, 0))) is False

def test_move_allowed_straight():
    lines = [
        "   ",
        " --",
        "   ",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    letter = Point(1, 1)
    assert pw._move_allowed(letter, Direction((0, 1))) is True
    assert pw._move_allowed(letter, Direction((0, -1))) is False
    assert pw._move_allowed(letter, Direction((1, 0))) is False
    assert pw._move_allowed(letter, Direction((-1, 0))) is False

def test_move_allowed_straight2():
    lines = [
        "   ",
        " | ",
        " | ",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    letter = Point(1, 1)
    assert pw._move_allowed(letter, Direction((0, 1))) is False
    assert pw._move_allowed(letter, Direction((0, -1))) is False
    assert pw._move_allowed(letter, Direction((1, 0))) is True
    assert pw._move_allowed(letter, Direction((-1, 0))) is False

def test_move_not_allowed_straight():
    lines = [
        "   ",
        " -|",
        "   ",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    letter = Point(1, 1)
    assert pw._move_allowed(letter, Direction((0, 1))) is False
    assert pw._move_allowed(letter, Direction((0, -1))) is False
    assert pw._move_allowed(letter, Direction((1, 0))) is False
    assert pw._move_allowed(letter, Direction((-1, 0))) is False

def test_move_not_allowed_straight2():
    lines = [
        "   ",
        " |",
        " -  ",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    letter = Point(1, 1)
    assert pw._move_allowed(letter, Direction((0, 1))) is False
    assert pw._move_allowed(letter, Direction((0, -1))) is False
    assert pw._move_allowed(letter, Direction((1, 0))) is False
    assert pw._move_allowed(letter, Direction((-1, 0))) is False


def test_determine_new_direction_turns_from_plus():
    lines = [
        "@-+",
        "  |",
        "  x",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    plus = Point(0, 2)
    new_dir = pw._determine_new_direction(plus, Direction((0, 1)))
    assert tuple(new_dir) == (1, 0)

def test_determine_new_direction_turns_from_letter():
    lines = [
        "@-A",
        "  |",
        "  x",
    ]
    grid = Grid(lines)
    pw = PathWalker(grid)
    letter = Point(0, 2)
    new_dir = pw._determine_new_direction(letter, Direction((0, 1)))
    assert tuple(new_dir) == (1, 0)