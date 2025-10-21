from main import parse_input
from main import print_solution
from main import solve


def test_easy_20251008():
    dominoes, board, board_map, rules = parse_input("boards/easy-20251008.txt")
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
    dominoes, board, board_map, rules = parse_input("boards/medium-20251008.txt")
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
    dominoes, board, board_map, rules = parse_input("boards/hard-20251008.txt")
    solution = solve(board, board_map, dominoes, rules)
    test_solution = {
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
    # print_solution(solution)
    # print_solution(test_solution)
    assert solution == test_solution


def test_hard_20251009():
    dominoes, board, board_map, rules = parse_input("boards/hard-20251009.txt")
    solution = solve(board, board_map, dominoes, rules)
    test_solution = {
        (1 + 0j): 0,
        (2 + 0j): 0,
        (3 + 0j): 0,
        (4 + 0j): 0,
        (1 + 1j): 6,
        (4 + 1j): 1,
        (1 + 2j): 6,
        (4 + 2j): 1,
        3j: 6,
        (1 + 3j): 1,
        (2 + 3j): 1,
        (3 + 3j): 1,
        (4 + 3j): 1,
        (5 + 3j): 1,
        4j: 3,
        (1 + 4j): 4,
        (2 + 4j): 2,
        (3 + 4j): 3,
        (4 + 4j): 1,
        (5 + 4j): 4,
        5j: 3,
        (1 + 5j): 0,
        (2 + 5j): 2,
        (3 + 5j): 5,
        (4 + 5j): 5,
        (5 + 5j): 4,
        6j: 3,
        (1 + 6j): 3,
        (2 + 6j): 2,
        (3 + 6j): 5,
        (4 + 6j): 5,
        (5 + 6j): 5,
    }
    print_solution(solution)
    print()
    print_solution(test_solution)
    assert solution == test_solution


def test_easy_20251009():
    dominoes, board, board_map, rules = parse_input("boards/easy-20251009.txt")
    solution = solve(board, board_map, dominoes, rules)
    test_solution = {
        0j: 6,
        (3 + 0j): 4,
        1j: 6,
        (3 + 1j): 4,
        2j: 6,
        (3 + 2j): 5,
        3j: 4,
        (3 + 3j): 3,
        4j: 4,
        (1 + 4j): 1,
        (2 + 4j): 1,
        (3 + 4j): 5,
    }
    assert solution == test_solution


def test_hard_20251021():
    dominoes, board, board_map, rules = parse_input("boards/hard-20251021.txt")
    solution = solve(board, board_map, dominoes, rules)
    test_solution = {
        0j: 6,
        (1 + 0j): 6,
        (2 + 0j): 2,
        (3 + 0j): 2,
        (4 + 0j): 3,
        (5 + 0j): 3,
        (6 + 0j): 5,
        (7 + 0j): 5,
        1j: 1,
        (2 + 1j): 3,
        (5 + 1j): 1,
        (7 + 1j): 0,
        (2 + 2j): 4,
        (3 + 2j): 2,
        (4 + 2j): 0,
        (5 + 2j): 0,
        (2 + 3j): 3,
        (3 + 3j): 1,
        (4 + 3j): 1,
        (5 + 3j): 0,
        (1 + 4j): 6,
        (2 + 4j): 6,
        (3 + 4j): 4,
        (4 + 4j): 4,
        (5 + 4j): 3,
        (6 + 4j): 2,
        (1 + 5j): 5,
        (2 + 5j): 6,
        (3 + 5j): 4,
        (4 + 5j): 4,
        (5 + 5j): 2,
        (6 + 5j): 2,
    }
    assert solution == test_solution
