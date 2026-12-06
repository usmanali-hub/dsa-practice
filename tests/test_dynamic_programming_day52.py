import pytest

from dynamic_programming.maximum_subarray import maximum_subarray
from dynamic_programming.unique_paths import unique_paths


def test_maximum_subarray_single_element():
    assert maximum_subarray([5]) == 5
    assert maximum_subarray([-3]) == -3


def test_maximum_subarray_classic_example():
    assert maximum_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]


def test_maximum_subarray_all_negative_picks_the_least_negative_single_element():
    assert maximum_subarray([-8, -3, -6, -2, -5, -4]) == -2


def test_maximum_subarray_all_positive_sums_everything():
    assert maximum_subarray([1, 2, 3, 4]) == 10


def test_maximum_subarray_rejects_an_empty_list():
    with pytest.raises(ValueError):
        maximum_subarray([])


def test_unique_paths_single_row_or_column_has_exactly_one_path():
    assert unique_paths(1, 5) == 1
    assert unique_paths(5, 1) == 1


def test_unique_paths_single_cell_has_one_trivial_path():
    assert unique_paths(1, 1) == 1


def test_unique_paths_small_grid_matches_known_count():
    assert unique_paths(3, 2) == 3
    assert unique_paths(3, 7) == 28


def test_unique_paths_is_symmetric_in_rows_and_columns():
    assert unique_paths(3, 7) == unique_paths(7, 3)


def test_unique_paths_rejects_non_positive_dimensions():
    with pytest.raises(ValueError):
        unique_paths(0, 5)
    with pytest.raises(ValueError):
        unique_paths(5, 0)
