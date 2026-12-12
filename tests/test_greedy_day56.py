from greedy.best_time_to_buy_and_sell_stock_ii import max_profit
from greedy.task_scheduler import least_interval


def test_max_profit_basic_example_with_multiple_upswings():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 7


def test_max_profit_monotonically_increasing_captures_total_rise():
    assert max_profit([1, 2, 3, 4, 5]) == 4


def test_max_profit_monotonically_decreasing_never_trades():
    assert max_profit([5, 4, 3, 2, 1]) == 0


def test_max_profit_empty_or_single_day_has_no_profit():
    assert max_profit([]) == 0
    assert max_profit([5]) == 0


def test_max_profit_flat_prices_has_no_profit():
    assert max_profit([3, 3, 3, 3]) == 0


def test_task_scheduler_basic_example_needs_idle_slots():
    assert least_interval(["A", "A", "A", "B", "B", "B"], 2) == 8


def test_task_scheduler_zero_cooldown_needs_no_idling():
    assert least_interval(["A", "A", "A", "B", "B", "B"], 0) == 6


def test_task_scheduler_enough_distinct_tasks_fills_every_slot():
    assert least_interval(["A", "A", "A", "B", "B", "B", "C", "C", "C"], 2) == 9


def test_task_scheduler_empty_task_list():
    assert least_interval([], 2) == 0


def test_task_scheduler_single_task_type_forces_full_cooldowns():
    assert least_interval(["A", "A", "A"], 2) == 7
