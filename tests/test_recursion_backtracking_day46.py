from recursion_backtracking.combination_sum import combination_sum
from recursion_backtracking.permutations import permute


def test_permute_of_three_distinct_numbers_returns_all_six_orderings():
    result = {tuple(p) for p in permute([1, 2, 3])}
    assert len(result) == 6
    assert result == {
        (1, 2, 3),
        (1, 3, 2),
        (2, 1, 3),
        (2, 3, 1),
        (3, 1, 2),
        (3, 2, 1),
    }


def test_permute_single_element():
    assert permute([7]) == [[7]]


def test_permute_empty_list_returns_one_empty_permutation():
    assert permute([]) == [[]]


def test_permute_every_result_is_a_valid_rearrangement():
    nums = [1, 2, 3, 4]
    for p in permute(nums):
        assert sorted(p) == nums
        assert len(p) == len(nums)


def test_combination_sum_finds_all_combinations_for_the_classic_example():
    result = {tuple(sorted(c)) for c in combination_sum([2, 3, 6, 7], 7)}
    assert result == {(2, 2, 3), (7,)}


def test_combination_sum_allows_reusing_the_same_candidate():
    result = {tuple(sorted(c)) for c in combination_sum([2], 4)}
    assert result == {(2, 2)}


def test_combination_sum_no_combination_possible_returns_empty_list():
    assert combination_sum([5], 3) == []


def test_combination_sum_every_result_actually_sums_to_target():
    for combo in combination_sum([2, 3, 5], 8):
        assert sum(combo) == 8
