import pytest

from dynamic_programming.climbing_stairs import climbing_stairs
from dynamic_programming.coin_change import coin_change


def test_climbing_stairs_base_cases():
    assert climbing_stairs(1) == 1
    assert climbing_stairs(2) == 2


def test_climbing_stairs_matches_known_fibonacci_style_counts():
    assert climbing_stairs(3) == 3
    assert climbing_stairs(4) == 5
    assert climbing_stairs(5) == 8


def test_climbing_stairs_rejects_non_positive_n():
    with pytest.raises(ValueError):
        climbing_stairs(0)
    with pytest.raises(ValueError):
        climbing_stairs(-1)


def test_coin_change_exact_match_uses_one_coin():
    assert coin_change([1, 2, 5], 5) == 1


def test_coin_change_classic_example():
    assert coin_change([1, 2, 5], 11) == 3  # 5 + 5 + 1


def test_coin_change_returns_minus_one_when_amount_is_unreachable():
    assert coin_change([2], 3) == -1


def test_coin_change_zero_amount_needs_zero_coins():
    assert coin_change([1, 2, 5], 0) == 0


def test_coin_change_prefers_fewer_coins_over_greedy_largest_first():
    # Greedy largest-coin-first would pick 4 + 1 + 1 = 3 coins; the true optimum is 3 + 3 = 2.
    assert coin_change([1, 3, 4], 6) == 2


def test_coin_change_rejects_negative_amount():
    with pytest.raises(ValueError):
        coin_change([1, 2, 5], -1)
