from recursion_backtracking.n_queens import solve_n_queens
from recursion_backtracking.palindrome_partitioning import partition


def test_partition_aab_returns_both_valid_partitions():
    result = {tuple(p) for p in partition("aab")}
    assert result == {("a", "a", "b"), ("aa", "b")}


def test_partition_single_character_is_its_own_partition():
    assert partition("a") == [["a"]]


def test_partition_every_piece_in_every_result_is_a_real_palindrome():
    for pieces in partition("aabcbcc"):
        for piece in pieces:
            assert piece == piece[::-1]


def test_partition_every_result_reassembles_to_the_original_string():
    s = "racecarxyz"
    for pieces in partition(s):
        assert "".join(pieces) == s


def test_n_queens_four_returns_the_two_known_solutions():
    solutions = solve_n_queens(4)
    assert len(solutions) == 2
    expected = {
        tuple(s) for s in (
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        )
    }
    assert {tuple(s) for s in solutions} == expected


def test_n_queens_one_has_a_single_trivial_solution():
    assert solve_n_queens(1) == [["Q"]]


def test_n_queens_two_and_three_have_no_solution():
    assert solve_n_queens(2) == []
    assert solve_n_queens(3) == []


def test_n_queens_eight_has_ninety_two_solutions():
    assert len(solve_n_queens(8)) == 92


def test_n_queens_every_solution_has_exactly_one_queen_per_row_and_column():
    for board in solve_n_queens(5):
        assert all(row.count("Q") == 1 for row in board)
        columns_used = [row.index("Q") for row in board]
        assert len(set(columns_used)) == len(columns_used)
