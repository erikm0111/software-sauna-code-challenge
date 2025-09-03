from typing import Set, Tuple

DirectionTuple = Tuple[int, int]


class Direction:
    VERTICAL: Set[DirectionTuple] = {(-1, 0), (1, 0)}
    HORIZONTAL: Set[DirectionTuple] = {(0, -1), (0, 1)}

    def __init__(self, direction: DirectionTuple):
        self._dir: DirectionTuple = direction

    def __iter__(self):
        return iter(self._dir)

    @classmethod
    def all(cls) -> Set[DirectionTuple]:
        return cls.VERTICAL | cls.HORIZONTAL

    def is_vertical(self) -> bool:
        return self._dir in Direction.VERTICAL

    def is_horizontal(self) -> bool:
        return self._dir in Direction.HORIZONTAL

    def perpendiculars(self) -> Set[DirectionTuple]:
        return Direction.HORIZONTAL if self.is_vertical() else Direction.VERTICAL
