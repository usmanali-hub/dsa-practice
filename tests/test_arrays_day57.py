from arrays.majority_element import majority_element
from arrays.three_sum import three_sum


def test_majority_element_basic_example():
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2


def test_majority_element_simple_pair():
    assert majority_element([3, 2, 3]) == 3


def test_majority_element_single_element():
    assert majority_element([7]) == 7


def test_majority_element_all_same():
    assert majority_element([5, 5, 5, 5]) == 5


def test_majority_element_exact_majority_with_odd_length():
    assert majority_element([1, 1, 1, 2, 3]) == 1


def test_three_sum_basic_example():
    result = {tuple(sorted(t)) for t in three_sum([-1, 0, 1, 2, -1, -4])}
    assert result == {(-1, -1, 2), (-1, 0, 1)}


def test_three_sum_no_triplets():
    assert three_sum([0, 1, 1]) == []


def test_three_sum_all_zeros():
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]


def test_three_sum_empty_and_too_short():
    assert three_sum([]) == []
    assert three_sum([1, -1]) == []


def test_three_sum_no_duplicate_triplets_with_many_repeats():
    result = three_sum([-2, 0, 0, 2, 2])
    assert result == [[-2, 0, 2]]
