from sudoku import parse_board, validate_solution

def test_parse_board():
    assert parse_board("0" * 81) == [0] * 81

def test_validate_solution():
    board = (
        "534678912"
        "672195348"
        "198342567"
        "859761423"
        "426853791"
        "713924856"
        "961537284"
        "287419635"
        "345286179"
)

    assert validate_solution(board) == True