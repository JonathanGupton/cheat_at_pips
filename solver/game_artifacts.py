from dataclasses import dataclass
from dataclasses import field
from typing import Callable
from typing import Generator
from typing import Iterator
from typing import Sequence

Position = complex
Region = str


@dataclass
class RuleOperation:
    _check: Callable[[Sequence[int], int | None], bool]
    _partial_check: Callable[[Sequence[int | None], int | None], bool]

    def check(self, values: Sequence[int | None], target=None) -> bool:
        if None in values:
            return self._partial_check(values, target)
        else:
            return self._check(values, target)


@dataclass(slots=True)
class Rule:
    locs: str
    op: RuleOperation
    target: int | None = None

    def check(self, values: Sequence[int | None]) -> bool:
        return self.op.check(values, self.target)


@dataclass(slots=True)
class RuleContainer:
    rules: dict[Region, Rule] = field(default_factory=dict)

    def __getitem__(self, key: Region) -> Rule:
        return self.rules[key]

    def __setitem__(self, key: Region, value: Rule) -> None:
        self.rules[key] = value


@dataclass(slots=True, frozen=True)
class Domino:
    value: tuple[int, int]
    placement: tuple[Position, Position] | None = None

    def __getitem__(self, item: int) -> int:
        if item not in (0, 1):
            raise ValueError("Domino.__getitem__ only accepts 0 and 1")
        return self.value[item]


@dataclass(slots=True, frozen=True)
class DominoContainer:
    dominoes: tuple[Domino, ...]

    def __iter__(self) -> Iterator[Domino]:
        return iter(self.dominoes)

    def __getitem__(self, i: int) -> Domino:
        return self.dominoes[i]


@dataclass(slots=True, frozen=True)
class PlayedDominoes:
    dominoes: tuple[Domino, ...]

    def __contains__(self, item: Domino):
        return item in self.dominoes


@dataclass
class Board:
    position_region: dict[Position, Region]
    region_positions: dict[Region, tuple[Position, ...]]

    def get_region(self, r: Region) -> tuple[Position, ...]:
        return self.region_positions.get(r)

    def yield_adjacent(self, p: Position) -> Generator[complex, None, None]:
        for direction in (complex(-1, 0), complex(1, 0), complex(0, -1), complex(0, 1)):
            if p + direction in self.position_region:
                yield p + direction

    def __str__(self) -> str:
        x_lim = 0
        y_lim = 0
        for v in self.position_region.keys():
            x_lim = max(x_lim, int(v.real))
            y_lim = max(y_lim, int(v.imag))
        screen = [["." for _ in range(x_lim + 1)] for _ in range(y_lim + 1)]
        for k, v in self.position_region.items():
            x, y = int(k.real), int(k.imag)
            screen[y][x] = v
        return "\n".join("".join(map(str, row)) for row in screen)


@dataclass
class Solution:
    pass
