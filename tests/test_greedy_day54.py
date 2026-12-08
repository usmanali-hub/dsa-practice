from greedy.gas_station import can_complete_circuit
from greedy.lemonade_change import lemonade_change


def test_lemonade_change_basic_success_case():
    assert lemonade_change([5, 5, 5, 10, 20]) is True


def test_lemonade_change_prefers_breaking_a_ten_over_three_fives():
    # After [5, 5, 5, 10], holding two $5s and one $10. A $20 customer should use the $10+$5
    # (not three $5s), leaving a $5 in reserve for the next $10 customer.
    assert lemonade_change([5, 5, 5, 10, 20, 10]) is True


def test_lemonade_change_fails_without_a_five_for_a_ten():
    assert lemonade_change([10, 10]) is False


def test_lemonade_change_fails_when_twenty_customer_cant_be_satisfied():
    assert lemonade_change([5, 5, 20, 20]) is False


def test_lemonade_change_all_fives_always_succeeds():
    assert lemonade_change([5, 5, 5, 5, 5]) is True


def test_lemonade_change_empty_queue_succeeds_trivially():
    assert lemonade_change([]) is True


def test_gas_station_basic_example_finds_the_valid_start():
    gas = [1, 2, 3, 4, 5]
    cost = [3, 4, 5, 1, 2]
    assert can_complete_circuit(gas, cost) == 3


def test_gas_station_returns_minus_one_when_total_gas_is_insufficient():
    gas = [2, 3, 4]
    cost = [3, 4, 3]
    assert can_complete_circuit(gas, cost) == -1


def test_gas_station_single_station_that_breaks_even():
    assert can_complete_circuit([5], [5]) == 0


def test_gas_station_single_station_insufficient():
    assert can_complete_circuit([4], [5]) == -1


def test_gas_station_start_must_be_the_last_station():
    gas = [3, 1, 1]
    cost = [1, 2, 2]
    assert can_complete_circuit(gas, cost) == 0
