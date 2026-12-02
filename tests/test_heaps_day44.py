import pytest

from heaps.find_median_from_stream import MedianFinder
from heaps.reorganize_string import reorganize_string


def test_median_finder_odd_count_returns_the_middle_value():
    mf = MedianFinder()
    for n in (5, 2, 8):
        mf.add_num(n)
    assert mf.find_median() == 5


def test_median_finder_even_count_averages_the_two_middle_values():
    mf = MedianFinder()
    for n in (5, 2, 8, 10):
        mf.add_num(n)
    assert mf.find_median() == 6.5


def test_median_finder_stays_correct_as_numbers_keep_arriving():
    import statistics

    mf = MedianFinder()
    seen: list[int] = []
    for n in (41, 35, 62, 5, 97, 108, 12, 2, 70, 23):
        mf.add_num(n)
        seen.append(n)
        assert mf.find_median() == statistics.median(seen)


def test_median_finder_rejects_empty_query():
    with pytest.raises(ValueError):
        MedianFinder().find_median()


def test_reorganize_string_no_two_adjacent_characters_match():
    result = reorganize_string("aab")
    assert len(result) == 3
    assert all(result[i] != result[i + 1] for i in range(len(result) - 1))
    assert sorted(result) == sorted("aab")


def test_reorganize_string_impossible_case_returns_empty_string():
    assert reorganize_string("aaab") == ""


def test_reorganize_string_single_character_returns_itself():
    assert reorganize_string("a") == "a"


def test_reorganize_string_already_alternating_counts_works():
    result = reorganize_string("aaabbbcc")
    assert len(result) == 8
    assert all(result[i] != result[i + 1] for i in range(len(result) - 1))
    assert sorted(result) == sorted("aaabbbcc")
