import pytest

from grid import Grid
from path_walker import InvalidMapError, PathWalker

VALID_CASES = [
    (
        "basic",
        [
            "  @---A---+",
            "          |",
            "  x-B-+   C",
            "      |   |",
            "      +---+",
        ],
        "ACB",
        "@---A---+|C|+---+|+-B-x",
    ),
    (
        "go_straight_through_intersections",
        [
            "  @",
            "  | +-C--+",
            "  A |    |",
            "  +---B--+",
            "    |      x",
            "    |      |",
            "    +---D--+",
        ],
        "ABCD",
        "@|A+---B--+|+--C-+|-||+---D--+|x",
    ),
    (
        "letters_on_turns",
        [
            "  @---A---+",
            "          |",
            "  x-B-+   |",
            "      |   |",
            "      +---C",
        ],
        "ACB",
        "@---A---+|||C---+|+-B-x",
    ),
    (
        "ignore_visited_letters",
        [
            "     +-O-N-+",
            "     |     |",
            "     |   +-I-+",
            " @-G-O-+ | | |",
            "     | | +-+ E",
            "     +-+     S",
            "             |",
            "             x",
        ],
        "GOONIES",
        "@-G-O-+|+-+|O||+-O-N-+|I|+-+|+-I-+|ES|x",
    ),
    (
        "compact_space",
        [
            " +-L-+",
            " |  +A-+",
            "@B+ ++ H",
            " ++    x",
        ],
        "BLAH",
        "@B+++B|+-L-+A+++A-+Hx",
    ),
    (
        "ignore_after_end",
        [
            "  @-A--+",
            "       |",
            "       +-B--x-C--D",
        ],
        "AB",
        "@-A--+|+-B--x",
    ),
    (
        "only_letters",
        [
            "  @AAAAAA",
            "        A",
            "       xA",
        ],
        "AAAAAAAA",
        "@AAAAAAAAx",
    ),
    (
        "go_straight_through_intersections_v2",
        [
            "  @",
            "  | +-C--+",
            "  A |    |",
            "  +---B--+",
            "    |       ",
            "  x-|------+",
            "    |      |",
            "    +---D--+",
        ],
        "ABCD",
        "@|A+---B--+|+--C-+|-|||+---D--+|+------|-x",
    ),
    (
        "prefer_straight_on_letter",
        [
            "  @---A---+",
            "      x   |",
            "      |   C",
            "      |   |",
            "      +---+",
        ],
        "AC",
        "@---A---+|C|+---+||x",
    ),
]

@pytest.mark.parametrize(
    "name,lines,exp_letters,exp_path",
    VALID_CASES,
    ids=[c[0] for c in VALID_CASES],
)
def test_acceptance_valid_maps(name, lines, exp_letters, exp_path):
    grid = Grid(lines)
    result = PathWalker(grid).walk()
    assert result.letters == exp_letters
    assert result.path == exp_path


INVALID_CASES = [
    (
        "missing_start",
        [
            "     -A---+",
            "          |",
            "  x-B-+   C",
            "      |   |",
            "      +---+",
        ],
        InvalidMapError,
        "No start point"
    ),
    (
        "missing_end",
        [
            "   @--A---+",
            "          |",
            "    B-+   C",
            "      |   |",
            "      +---+",
        ],
        InvalidMapError,
        "No end point"
    ),
    (
        "multiple_starting_points",
        [
            "   @--A-@-+",
            "          |",
            "  x-B-+   C",
            "      |   |",
            "      +---+",
        ],
        InvalidMapError,
        "Multiple start points"
    ),
    (
        "fork_in_path",
        [
            "        x-B",
            "          |",
            "   @--A---+",
            "          |",
            "     x+   C",
            "      |   |",
            "      +---+",
        ],
        InvalidMapError,
        "Fork in path"
    ),
    (
        "broken_path",
        [
            "   @--A-+",
            "        |",
            "         ",
            "        B-x",
        ],
        InvalidMapError,
        "Broken path"
    ),
    ("multiple_starting_paths", ["  x-B-@-A-x"], InvalidMapError, "Multiple start paths"),
    ("fake_turn", ["  @-A-+-B-x"], InvalidMapError, "Fake turn"),
    (
        "fake_turn_v2",
        [
            "   @--A-+",
            "        |",
            "        +",
            "        |",
            "        B-x",
        ],
        InvalidMapError,
        "Fake turn"
    ),
    ("fake_turn_v3", ["  @++++x"], InvalidMapError, "Fake turn"),
    (
        "fork_in_path_v2",
        [
            "  x",
            "  |",
            "@-++",
            "  ++",
        ],
        InvalidMapError,
        "Fork in path"
    ),
    (
        "multiple_start_paths_v2",
        [
            "   @--A-+",
            "   |    |",
            "   +----+",
            "        B-x",
        ],
        InvalidMapError,
        "Multiple start paths"
    ),
    ("invalid_char", ["  @--;---x"], ValueError, "Invalid character ';' at row 0, col 5"),
]

@pytest.mark.parametrize(
    "name,lines,exc,msg",
    INVALID_CASES,
    ids=[c[0] for c in INVALID_CASES],
)
def test_acceptance_invalid_maps(name, lines, exc, msg):
    with pytest.raises(exc, match=msg):
        grid = Grid(lines)
        PathWalker(grid).walk()