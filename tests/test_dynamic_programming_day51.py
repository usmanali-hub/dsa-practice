from dynamic_programming.house_robber import house_robber
from dynamic_programming.longest_increasing_subsequence import (
    longest_increasing_subsequence,
)


def test_house_robber_empty_list():
    assert house_robber([]) == 0


def test_house_robber_single_house():
    assert house_robber([5]) == 5


def test_house_robber_two_houses_picks_the_larger():
    assert house_robber([2, 9]) == 9


def test_house_robber_classic_example():
    assert house_robber([1, 2, 3, 1]) == 4  # rob house 0 and house 2: 1 + 3


def test_house_robber_alternating_is_sometimes_not_optimal():
    # Skipping every other house isn't always best: robbing 1, 2 adjacent houses isn't allowed,
    # but here the best is houses at indices 1 and 3 (2 + 9 = 11), not 0 and 2 (2 + 1 = 3).
    assert house_robber([2, 2, 1, 9]) == 11


def test_house_robber_never_robs_two_adjacent_houses_in_the_optimum():
    # All equal values: the optimum must skip every other house, so it can't be more than
    # ceil(n / 2) houses' worth.
    money = [5, 5, 5, 5, 5]
    assert house_robber(money) == 15  # houses 0, 2, 4


def test_lis_empty_list_is_zero():
    assert longest_increasing_subsequence([]) == 0


def test_lis_single_element():
    assert longest_increasing_subsequence([7]) == 1


def test_lis_classic_example():
    assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # 2, 3, 7, 18 (or ...101)


def test_lis_entirely_decreasing_is_one():
    assert longest_increasing_subsequence([5, 4, 3, 2, 1]) == 1


def test_lis_entirely_increasing_is_the_whole_list():
    assert longest_increasing_subsequence([1, 2, 3, 4, 5]) == 5


def test_lis_does_not_require_the_subsequence_to_end_at_the_last_element():
    # The longest increasing run (1, 2, 3, 4) ends in the middle; the trailing 0 must not raise it.
    assert longest_increasing_subsequence([1, 2, 3, 4, 0]) == 4


def test_lis_duplicates_do_not_count_as_increasing():
    assert longest_increasing_subsequence([2, 2, 2, 2]) == 1
