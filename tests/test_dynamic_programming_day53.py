import pytest

from dynamic_programming.knapsack import knapsack
from dynamic_programming.word_break import word_break


def test_word_break_classic_example():
    assert word_break("leetcode", ["leet", "code"]) is True


def test_word_break_requires_reusing_a_word_more_than_once():
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    assert word_break("aaaaaaa", ["a", "aa"]) is True


def test_word_break_empty_string_is_trivially_true():
    assert word_break("", ["a"]) is True


def test_word_break_no_dictionary_fails_for_a_nonempty_string():
    assert word_break("hello", []) is False


def test_word_break_whole_string_already_a_single_word():
    assert word_break("apple", ["apple", "pear"]) is True


def test_word_break_can_reuse_the_same_word_multiple_times():
    assert word_break("pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"]) is True


def test_knapsack_classic_example():
    # item 1: weight 1, value 1; item 2: weight 3, value 4; item 3: weight 4, value 5
    # capacity 4: best is items 1+2 (weight 4, value 5) ties item 3 alone (weight 4, value 5)
    assert knapsack([1, 3, 4], [1, 4, 5], 4) == 5


def test_knapsack_cannot_take_an_item_twice():
    # Without the 0/1 constraint (unlimited reuse, like coin_change), capacity 10 with one item of
    # weight 5 and value 10 would allow taking it twice for value 20; 0/1 caps it at one use.
    assert knapsack([5], [10], 10) == 10


def test_knapsack_zero_capacity_takes_nothing():
    assert knapsack([1, 2, 3], [10, 20, 30], 0) == 0


def test_knapsack_skips_an_item_that_does_not_fit():
    assert knapsack([5, 1], [100, 1], 1) == 1


def test_knapsack_takes_everything_when_capacity_allows():
    assert knapsack([1, 1, 1], [5, 6, 7], 3) == 18


def test_knapsack_rejects_mismatched_weights_and_values_lengths():
    with pytest.raises(ValueError):
        knapsack([1, 2], [1], 5)
