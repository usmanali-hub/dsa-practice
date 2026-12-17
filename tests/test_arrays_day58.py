from arrays.missing_number import missing_number
from arrays.subarray_sum_equals_k import subarray_sum


def test_missing_number_basic_example():
    assert missing_number([3, 0, 1]) == 2


def test_missing_number_missing_largest():
    assert missing_number([0, 1]) == 2


def test_missing_number_single_element_zero():
    assert missing_number([1]) == 0


def test_missing_number_missing_middle():
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8


def test_subarray_sum_basic_example():
    assert subarray_sum([1, 1, 1], 2) == 2


def test_subarray_sum_single_match():
    assert subarray_sum([1, 2, 3], 3) == 2


def test_subarray_sum_with_negatives():
    assert subarray_sum([1, -1, 0], 0) == 3


def test_subarray_sum_no_match():
    assert subarray_sum([1, 2, 3], 100) == 0


def test_subarray_sum_whole_array():
    assert subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4
