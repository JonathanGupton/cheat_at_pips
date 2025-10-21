from typing import Sequence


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
