import re
import time
from copy import deepcopy
from dataclasses import dataclass
from collections import defaultdict
from typing import Generator
from typing import Sequence

Domino = tuple[int, int]
Position = complex


@dataclass(slots=True)
class Rule:
    locs: str
    op: str
    target: int | None = None


def parse_input(fp: str):
    with open(fp, "r") as f:
        dominoes, board, rules_str = f.read().split("\n\n")
    parsed_dominoes = parse_dominoes(dominoes)
    position_char, char_positions = parse_board(board)
    rules = parse_rules(rules_str)
    return parsed_dominoes, position_char, char_positions, rules


def parse_board(board: str) -> tuple[dict[Position, str], dict[str, list[Position]]]:
    char_positions: dict[str, list[Position]] = defaultdict(list)
    position_char: dict[Position, str] = {}
    for y, row in enumerate(board.splitlines()):
        for x, col in enumerate(row):
            if match := re.match(r"\w", col):
                loc = complex(x, y)
                character = match.string
                position_char[loc] = character
                char_positions[character].append(loc)
    return position_char, char_positions


def parse_dominoes(domino_str: str) -> tuple[Domino, ...]:
    """Convert string of domino values into separated tuples"""
    _dominoes = []
    l = len(domino_str)
    i = 0
    while i + 1 < l:
        _dominoes.append((int(domino_str[i]), int(domino_str[i + 1])))
        i += 2
    return tuple(_dominoes)


def parse_rules(rules_str: str) -> dict[str, Rule]:
    parsed = {}
    rules_re = r"(\w)\s([+=<>n]{1})\s?(\d+)?"
    for line in rules_str.splitlines():
        match = re.match(rules_re, line)
        loc, op, target = match.groups()
        try:
            target = int(target)
        except TypeError:
            pass
        parsed[loc] = Rule(loc, op, target)
    return parsed


def add(values: Sequence[int], target: int) -> bool:
    return sum(values) == target


def equals(values: Sequence[int], _: None = None) -> bool:
    return all(values[0] == v for v in values)


def lt(values: Sequence[int], target: int) -> bool:
    return sum(values) < target


def gt(values: Sequence[int], target: int) -> bool:
    return sum(values) > target


def ne(values: Sequence[int], _: None) -> bool:
    return not equals(values)


OPERATIONS_MAP = {"+": add, "=": equals, "<": lt, ">": gt, "n": ne}


def generate_directions(start: Position) -> Generator[Position, None, None]:
    for direction in (complex(-1, 0), complex(1, 0), complex(0, -1), complex(0, 1)):
        yield start + direction


def validate_rules(
    played_dominoes: dict[Position, int],
    rules: dict[str, Rule],
    board_map: dict[str, list[Position]],
) -> bool:
    for rule_loc, rule in rules.items():
        played_values = tuple(played_dominoes.get(val) for val in board_map[rule_loc])
        if all(v is not None for v in played_values) and not OPERATIONS_MAP[rule.op](
            played_values, rule.target
        ):
            return False
    return True


def solve(
    board: dict[Position, str],
    board_map: dict[str, list[Position]],
    dominoes: tuple[Domino],
    rules: dict[str, Rule],
) -> dict[Position, int]:

    def _solve(
        available_dominoes: tuple[Domino, ...],
        positions_remaining: set[Position],
        position_val: dict[Position, int],
    ) -> dict[Position, int] | None:

        if not available_dominoes and not positions_remaining:
            # winning position is found
            return position_val
        new_positions = positions_remaining.copy()
        next_position = new_positions.pop()
        for domino in available_dominoes:
            new_available_dominoes = tuple(d for d in available_dominoes if d != domino)
            for adjacent in generate_directions(next_position):
                if adjacent in positions_remaining:
                    # try one way
                    new_position_val = deepcopy(position_val)
                    new_position_val[next_position] = domino[0]
                    new_position_val[adjacent] = domino[1]
                    if validate_rules(new_position_val, rules, board_map):
                        new_positions.remove(adjacent)
                        result = _solve(
                            new_available_dominoes, new_positions, new_position_val
                        )
                        new_positions.add(adjacent)
                        if result:
                            return result

                    # flip the domino, continue if dominoe is a double
                    if domino[0] == domino[1]:
                        continue

                    new_position_val[next_position] = domino[1]
                    new_position_val[adjacent] = domino[0]
                    if validate_rules(new_position_val, rules, board_map):
                        new_positions.remove(adjacent)
                        result = _solve(
                            new_available_dominoes, new_positions, new_position_val
                        )
                        new_positions.add(adjacent)
                        if result:
                            return result

    positions_remaining = set(k for k in board.keys())
    position_val = {position: None for position in board.keys()}
    available_dominoes = dominoes
    return _solve(available_dominoes, positions_remaining, position_val)


def print_solution(solution: dict[Position, int]) -> None:
    x_lim = 0
    y_lim = 0
    for v in solution.keys():
        x_lim = max(x_lim, int(v.real))
        y_lim = max(y_lim, int(v.imag))
    screen = [["." for _ in range(x_lim + 1)] for _ in range(y_lim + 1)]
    for k, v in solution.items():
        x, y = int(k.real), int(k.imag)
        screen[y][x] = v

    print("\n".join("".join(map(str, row)) for row in screen))


if __name__ == "__main__":
    dominoes, board, board_map, rules = parse_input("hard-20251009.txt")
    start = time.time()
    solution = solve(board, board_map, dominoes, rules)
    stop = time.time()
    print_solution(solution)
    print(stop - start)
