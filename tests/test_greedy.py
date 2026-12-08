from greedy.assign_cookies import find_content_children
from greedy.jump_game import can_jump


def test_assign_cookies_basic_example():
    assert find_content_children([1, 2, 3], [1, 1]) == 1


def test_assign_cookies_every_child_satisfied():
    assert find_content_children([1, 2], [1, 2, 3]) == 2


def test_assign_cookies_no_cookies_big_enough():
    assert find_content_children([5, 10], [1, 2, 3]) == 0


def test_assign_cookies_no_children():
    assert find_content_children([], [1, 2, 3]) == 0


def test_assign_cookies_no_cookies():
    assert find_content_children([1, 2], []) == 0


def test_assign_cookies_order_independent():
    assert find_content_children([3, 1, 2], [2, 1, 3]) == 3


def test_jump_game_reaches_the_end():
    assert can_jump([2, 3, 1, 1, 4]) is True


def test_jump_game_gets_stuck():
    assert can_jump([3, 2, 1, 0, 4]) is False


def test_jump_game_single_element_is_trivially_reachable():
    assert can_jump([0]) is True


def test_jump_game_all_zeros_except_first_fails_past_length_one():
    assert can_jump([1, 0, 0]) is False


def test_jump_game_large_first_jump_covers_everything():
    assert can_jump([5, 0, 0, 0, 0]) is True
