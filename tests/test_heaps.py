from heaps.kth_largest_element import find_kth_largest
from heaps.last_stone_weight import last_stone_weight
from heaps.merge_k_sorted_lists import ListNode, merge_k_lists, to_linked_list, to_list
from heaps.top_k_frequent import top_k_frequent


def test_last_stone_weight_reduces_to_the_remaining_single_stone():
    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1


def test_last_stone_weight_two_equal_stones_cancel_to_zero():
    assert last_stone_weight([5, 5]) == 0


def test_last_stone_weight_single_stone_is_itself():
    assert last_stone_weight([3]) == 3


def test_last_stone_weight_empty_list_is_zero():
    assert last_stone_weight([]) == 0


def test_find_kth_largest_matches_sorting_for_several_k():
    nums = [3, 2, 1, 5, 6, 4]
    for k in range(1, len(nums) + 1):
        assert find_kth_largest(nums, k) == sorted(nums, reverse=True)[k - 1]


def test_find_kth_largest_handles_duplicates():
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_find_kth_largest_rejects_out_of_range_k():
    import pytest

    with pytest.raises(ValueError):
        find_kth_largest([1, 2, 3], 0)
    with pytest.raises(ValueError):
        find_kth_largest([1, 2, 3], 4)


def test_top_k_frequent_returns_the_most_common_elements():
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}


def test_top_k_frequent_k_equal_to_distinct_count_returns_everything():
    assert set(top_k_frequent([1, 2, 3], 3)) == {1, 2, 3}


def test_top_k_frequent_k_zero_returns_empty():
    assert top_k_frequent([1, 2, 3], 0) == []


def test_merge_k_lists_merges_three_sorted_lists_in_order():
    lists = [to_linked_list(v) for v in ([1, 4, 5], [1, 3, 4], [2, 6])]
    merged = merge_k_lists(lists)
    assert to_list(merged) == sorted([1, 4, 5, 1, 3, 4, 2, 6])


def test_merge_k_lists_handles_empty_lists_mixed_with_nonempty_ones():
    lists: list[ListNode | None] = [None, to_linked_list([1, 2]), None]
    assert to_list(merge_k_lists(lists)) == [1, 2]


def test_merge_k_lists_all_empty_returns_none():
    assert merge_k_lists([None, None]) is None


def test_merge_k_lists_ties_on_value_do_not_crash_and_preserve_all_nodes():
    lists = [to_linked_list([1, 1]), to_linked_list([1, 1])]
    assert to_list(merge_k_lists(lists)) == [1, 1, 1, 1]
