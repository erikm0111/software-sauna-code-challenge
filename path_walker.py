from dataclasses import dataclass
from typing import Tuple

from grid import Grid, Point
from direction import Direction

class InvalidMapError(Exception):
    pass

@dataclass(frozen=True)
class WalkResult:
    path: str
    letters: str

class PathWalker:
    def __init__(self, grid: Grid):
        self.grid = grid

    def walk(self) -> WalkResult:
        start_points = self.grid.find_all("@")
        if len(start_points) == 0:
            raise InvalidMapError("No start point")
        elif len(start_points) > 1:
            raise InvalidMapError("Multiple start points")

        end = self.grid.find_all("x")
        if len(end) == 0:
            raise InvalidMapError("No end point")

        curr_location = start_points[0]
        path = []
        letters = []
        visited = set()

        curr_direction: Direction | None = None
        directions: list[Direction] = []
        for drow, dcol in Direction.all():
            cand = Direction((drow, dcol))
            if self._move_allowed(curr_location, cand):
                directions.append(cand)

        if len(directions) > 1:
            raise InvalidMapError("Multiple start paths")
        elif len(directions) == 1:
            curr_direction = directions[0]
        else:
            raise InvalidMapError("No valid direction")

        max_steps = len(self.grid.lines) * max(len(line) for line in self.grid.lines)
        step = 0
        while step < max_steps:
            curr_ch = self.grid.get(curr_location)

            path.append(curr_ch)
            if curr_ch == "x":
                break
            if curr_ch.isupper() and curr_location not in visited:
                letters.append(curr_ch)
                visited.add(curr_location)

            curr_location, curr_direction = self._next_step(curr_location, curr_direction)
            step += 1

        return WalkResult("".join(path), "".join(letters))

    def _next_step(self, curr_location: Point, curr_direction: Direction) -> Tuple[Point, Direction]:
        curr_ch = self.grid.get(curr_location)
        # If we are on + we must turn perpendicular
        if curr_ch == "+":
            curr_direction = self._determine_new_direction(curr_location, curr_direction)
            curr_location = curr_location.move(*curr_direction)
            return curr_location, curr_direction

        # if we are on a letter, try straight first, otherwise try perpendicular
        if curr_ch.isupper():
            if self._move_allowed(curr_location, curr_direction):
                curr_location = curr_location.move(*curr_direction)
            else:
                curr_direction = self._determine_new_direction(curr_location, curr_direction)
                curr_location = curr_location.move(*curr_direction)
            return curr_location, curr_direction

        # other tiles should try straight
        if self._move_allowed(curr_location, curr_direction):
            curr_location = curr_location.move(*curr_direction)
            return curr_location, curr_direction

        raise InvalidMapError("Broken path")

    def _move_allowed(self, point: Point, direction: Direction) -> bool:
        next = point.move(*direction)
        next_ch = self.grid.get(next)

        if not next_ch or next_ch == " ":
            return False
        if next_ch in ("@", "x", "+") or next_ch.isupper():
            return True
        if next_ch == "-" and direction.is_horizontal():
            return True
        if next_ch == "|" and direction.is_vertical():
            return True

        # handle intersections
        if next_ch == "-" and direction.is_vertical():
            up    = next.move(-1, 0)
            down  = next.move( 1, 0)
            up_ch   = self.grid.get(up)
            down_ch = self.grid.get(down)
            if not up_ch or not down_ch:
                return False
            return ((up_ch   in ("|", "+") or (up_ch   and up_ch.isupper())) and
                    (down_ch in ("|", "+") or (down_ch and down_ch.isupper())))
        if next_ch == "|" and direction.is_horizontal():
            left  = next.move(0, -1)
            right = next.move(0,  1)
            left_ch  = self.grid.get(left)
            right_ch = self.grid.get(right)
            if not left_ch or not right_ch:
                return False
            return ((left_ch  in ("-", "+") or (left_ch  and left_ch.isupper())) and
                    (right_ch in ("-", "+") or (right_ch and right_ch.isupper())))
        return False

    def _determine_new_direction(self, point: Point, old_direction: Direction) -> Direction:
        new_direction_options = old_direction.perpendiculars()
        directions: list[Direction] = []
        for drow, dcol in new_direction_options:
            cand = Direction((drow, dcol))
            if self._move_allowed(point, cand):
                directions.append(cand)
        if len(directions) == 0:
            raise InvalidMapError("Fake turn")
        elif len(directions) == 1:
            return directions[0]
        else:
            raise InvalidMapError("Fork in path")