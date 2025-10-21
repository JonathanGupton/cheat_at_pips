import re
from collections import defaultdict
from typing import Any
from typing import Protocol
from solver.game_artifacts import DominoContainer
from solver.game_artifacts import RuleContainer
from solver.game_artifacts import Board
from solver.game_artifacts import Position
from solver.game_artifacts import Rule
from solver.game_artifacts import RuleOperation
from solver.rules import OPERATIONS_MAP
from solver.rules import OPERATIONS_EARLY_BREAK_MAP


class GameLoader(Protocol):
    @staticmethod
    def load(input_value: Any) -> tuple[DominoContainer, Board, RuleContainer]:
        pass


class GameStringLoader:

    def load(self, input_value: str) -> tuple[DominoContainer, Board, RuleContainer]:
        d, b, r = input_value.split("\n\n")
        dominoes = self.parse_dominoes(d)
        board = self.parse_board(b)
        rules = self.parse_rules(r)
        return dominoes, board, rules

    @staticmethod
    def parse_dominoes(domino_str: str) -> DominoContainer:
        if len(domino_str) % 2 != 0:
            raise ValueError(f"{domino_str} length {len(domino_str)} not even")
        _dominoes = []
        l = len(domino_str)
        i = 0
        while i + 1 < l:
            _dominoes.append((int(domino_str[i]), int(domino_str[i + 1])))
            i += 2
        return DominoContainer(tuple(_dominoes))

    @staticmethod
    def parse_board(board_str: str) -> Board:
        char_positions: dict[str, list[Position]] = defaultdict(list)
        position_char: dict[Position, str] = {}
        for y, row in enumerate(board_str.splitlines()):
            for x, col in enumerate(row):
                if match := re.match(r"\w", col):
                    loc = complex(x, y)
                    character = match.string
                    position_char[loc] = character
                    char_positions[character].append(loc)
        region_positions = {}
        for k, v in char_positions:
            region_positions[k] = tuple(v)
        return Board(position_region=position_char, region_positions=region_positions)

    @staticmethod
    def parse_rules(rules_str: str) -> RuleContainer:
        rc = RuleContainer()
        rules_re = r"(\w)\s([+=<>n]{1})\s?(\d+)?"
        for line in rules_str.splitlines():
            match = re.match(rules_re, line)
            loc, op, target = match.groups()
            try:
                target = int(target)
            except TypeError:
                pass
            rule_op_check = OPERATIONS_MAP[op]
            rule_op_partial = OPERATIONS_EARLY_BREAK_MAP[op]
            rule_operation = RuleOperation(
                _check=rule_op_check, _partial_check=rule_op_partial
            )
            rc[loc] = Rule(loc, rule_operation, target)
        return rc
