from dataclasses import dataclass
from typing import List, Optional

ALLOWED_CHARS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ|-+@x ")

@dataclass(frozen=True)
class Point:
    row: int
    col: int

    def move(self, drow: int, dcol: int) -> "Point":
        return Point(self.row + drow, self.col + dcol)


class Grid:
    def __init__(self, lines: List[str]):
        if not lines:
            raise ValueError('Empty grid')
        self._validate_chars(lines)
        self.lines = lines

    def __str__(self):
        content = ""
        for line in self.lines:
            content += str(list(line)) + "\n"
        return content

    def _validate_chars(self, lines: List[str]):
        for r, line in enumerate(lines):
            for c, ch in enumerate(line):
                if ch not in ALLOWED_CHARS:
                    raise ValueError(f"Invalid character '{ch}' at row {r}, col {c}")

    def get(self, p: Point) -> Optional[str]:
        if p.row < 0 or p.row >= len(self.lines):
            return None
        line = self.lines[p.row]
        if p.col < 0 or p.col >= len(line):
            return None
        return line[p.col]

    def find_all(self, symbol: str) -> List[Point]:
        found: List[Point] = []
        for r, line in enumerate(self.lines):
            for c, cell in enumerate(line):
                if cell == symbol:
                    found.append(Point(r, c))
        return found
