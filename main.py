import re
import time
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
    if len(domino_str) % 2 != 0:
        raise ValueError(f"{domino_str} length {len(domino_str)} not even")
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
    return len(set(values)) == len(values)


# EARLY BREAK FUNCTIONS - Returns True if the target can still be satisfied, e.g., the sum is less than 'add' target
# or the sum of values are still less than 'lt' target
def add_early_break(values: Sequence[int], target: int) -> bool:
    return sum(values) <= target


def equals_early_break(values: Sequence[int], _: None = None) -> bool:
    return all(values[0] == v for v in values)


def lt_early_break(values: Sequence[int], target: int) -> bool:
    return sum(values) < target


def gt_early_break(values: Sequence[int], target: int) -> bool:
    return True


def ne_early_break(values: Sequence[int], _: None) -> bool:
    return len(set(values)) == len(values)


OPERATIONS_MAP = {"+": add, "=": equals, "<": lt, ">": gt, "n": ne}
OPERATIONS_EARLY_BREAK_MAP = {
    "+": add_early_break,
    "=": equals_early_break,
    "<": lt_early_break,
    ">": gt_early_break,
    "n": ne_early_break,
}


def generate_directions(p: Position) -> Generator[Position, None, None]:
    for direction in (complex(-1, 0), complex(1, 0), complex(0, -1), complex(0, 1)):
        yield p + direction


def passes_rules_check(values, rule) -> bool:
    return OPERATIONS_MAP[rule.op](values, rule.target)


def passes_partial_rules_check(values, rule) -> bool:
    return OPERATIONS_EARLY_BREAK_MAP[rule.op](values, rule.target)


def validate_rules(
    played_dominoes: dict[Position, int],
    rules: dict[str, Rule],
    board_map: dict[str, list[Position]],
) -> bool:
    for rule_loc, rule in rules.items():
        played_values = tuple(played_dominoes.get(val) for val in board_map[rule_loc])

        #  if every location for a rule is filled, check if it passes the rule test
        if all(v is not None for v in played_values):
            if not passes_rules_check(played_values, rule):
                return False

        # if only some of the location is filled, see if we can break early
        elif any(partial := tuple(v for v in played_values if v)):
            partial = tuple(v for v in partial if v is not None)
            if not passes_partial_rules_check(partial, rule):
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
                    new_position_val = dict(position_val)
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
    dominoes, board, board_map, rules = parse_input("boards/hard-20251021.txt")
    start = time.time()
    solution = solve(board, board_map, dominoes, rules)
    stop = time.time()
    print_solution(solution)
    print(stop - start)
    print(solution)
