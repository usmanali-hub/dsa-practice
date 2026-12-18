from arrays.plus_one import plus_one
from arrays.rotate_array import rotate_array


def test_plus_one_basic_example():
    assert plus_one([1, 2, 3]) == [1, 2, 4]


def test_plus_one_trailing_nine():
    assert plus_one([1, 2, 9]) == [1, 3, 0]


def test_plus_one_all_nines():
    assert plus_one([9, 9, 9]) == [1, 0, 0, 0]


def test_plus_one_single_digit():
    assert plus_one([9]) == [1, 0]


def test_plus_one_does_not_mutate_input():
    original = [1, 2, 3]
    plus_one(original)
    assert original == [1, 2, 3]


def test_rotate_array_basic_example():
    assert rotate_array([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]


def test_rotate_array_k_larger_than_length():
    assert rotate_array([1, 2, 3], 4) == [3, 1, 2]


def test_rotate_array_k_zero_is_noop():
    assert rotate_array([1, 2, 3], 0) == [1, 2, 3]


def test_rotate_array_full_cycle_is_noop():
    assert rotate_array([1, 2, 3], 3) == [1, 2, 3]


def test_rotate_array_empty_list():
    assert rotate_array([], 5) == []
