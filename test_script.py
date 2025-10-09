from main import parse_input
from main import solve


def test_easy_20251008():
    dominoes, board, board_map, rules = parse_input("easy-20251008.txt")
    solution = solve(board, board_map, dominoes, rules)
    assert solution == {
        (1 + 4j): 3,
        (1 + 2j): 4,
        (3 + 1j): 0,
        (2 + 2j): 1,
        (3 + 0j): 0,
        (1 + 3j): 3,
        (3 + 2j): 0,
        4j: 6,
    }


def test_medium_20251008():
    dominoes, board, board_map, rules = parse_input("medium-20251008.txt")
    solution = solve(board, board_map, dominoes, rules)
    assert solution == {
        (2 + 2j): 0,
        (4 + 1j): 5,
        4j: 2,
        (4 + 2j): 3,
        (4 + 4j): 6,
        (2 + 1j): 1,
        (3 + 0j): 6,
        (3 + 5j): 4,
        (5 + 3j): 6,
        (2 + 5j): 4,
        (5 + 4j): 6,
        (1 + 4j): 6,
        (4 + 5j): 4,
        (3 + 3j): 5,
        (4 + 3j): 3,
        (3 + 2j): 1,
        (3 + 1j): 1,
        (3 + 4j): 5,
        (2 + 4j): 0,
        (2 + 3j): 0,
        (1 + 3j): 6,
        (6 + 4j): 5,
    }


def test_hard_20251008():
    dominoes, board, board_map, rules = parse_input("hard-20251008.txt")
    solution = solve(board, board_map, dominoes, rules)
    assert solution == {
        (2 + 2j): 5,
        (3 + 4j): 1,
        (4 + 1j): 0,
        4j: 0,
        (3 + 2j): 6,
        (1 + 0j): 4,
        0j: 4,
        (4 + 0j): 1,
        (2 + 0j): 3,
        (4 + 3j): 4,
        (1 + 2j): 6,
        (3 + 0j): 0,
        (1 + 4j): 1,
        (4 + 2j): 3,
        1j: 1,
        2j: 3,
        (2 + 4j): 1,
        (1 + 3j): 0,
        (4 + 4j): 1,
        (2 + 1j): 2,
        3j: 0,
        (3 + 3j): 5,
    }
