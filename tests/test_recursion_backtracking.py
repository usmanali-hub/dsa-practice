from recursion_backtracking.subsets import subsets
from recursion_backtracking.word_search import exist


def test_subsets_of_three_elements_returns_all_eight():
    result = {tuple(sorted(s)) for s in subsets([1, 2, 3])}
    expected = {(), (1,), (2,), (3,), (1, 2), (1, 3), (2, 3), (1, 2, 3)}
    assert result == expected
    assert len(subsets([1, 2, 3])) == 8


def test_subsets_of_empty_list_is_just_the_empty_subset():
    assert subsets([]) == [[]]


def test_subsets_single_element():
    assert sorted(map(tuple, subsets([5]))) == [(), (5,)]


def test_word_search_finds_a_word_along_a_path():
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert exist(board, "ABCCED") is True
    assert exist(board, "SEE") is True


def test_word_search_rejects_a_word_that_would_reuse_a_cell():
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert exist(board, "ABCB") is False


def test_word_search_empty_word_is_trivially_found():
    assert exist([["A"]], "") is True


def test_word_search_leaves_the_board_unmodified_after_searching():
    board = [["A", "B"], ["C", "D"]]
    original = [row[:] for row in board]
    exist(board, "ABDC")
    assert board == original
