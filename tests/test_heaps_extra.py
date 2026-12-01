import pytest

from heaps.k_closest_points import k_closest
from heaps.task_scheduler import least_interval


def test_k_closest_returns_the_nearest_points_by_euclidean_distance():
    points = [(1, 3), (-2, 2), (5, 8), (0, 1)]
    result = set(k_closest(points, k=2))
    assert result == {(-2, 2), (0, 1)}


def test_k_closest_k_equal_to_all_points_returns_everything():
    points = [(1, 1), (2, 2), (3, 3)]
    assert set(k_closest(points, k=3)) == set(points)


def test_k_closest_rejects_out_of_range_k():
    with pytest.raises(ValueError):
        k_closest([(1, 1)], k=0)
    with pytest.raises(ValueError):
        k_closest([(1, 1)], k=2)


def test_k_closest_origin_itself_is_always_closest():
    points = [(0, 0), (5, 5), (-3, -3)]
    assert k_closest(points, k=1) == [(0, 0)]


def test_least_interval_needs_idle_slots_for_three_repeated_tasks():
    assert least_interval(list("AAABBB"), 2) == 8


def test_least_interval_with_no_cooldown_needs_no_idle_slots():
    assert least_interval(list("AAABBB"), 0) == 6


def test_least_interval_many_distinct_tasks_fill_the_cooldown_gaps():
    tasks = list("AAAAAABCDEFG")  # six A's plus one each of B-G
    assert least_interval(tasks, 2) == 16


def test_least_interval_single_task_type_needs_full_cooldown_between_each():
    assert least_interval(list("AAA"), 2) == 7  # A . . A . . A


def test_least_interval_rejects_negative_cooldown():
    with pytest.raises(ValueError):
        least_interval(["A"], -1)
