import pytest

from recursion_backtracking.generate_parentheses import generate_parentheses
from recursion_backtracking.letter_combinations import letter_combinations


def test_letter_combinations_of_23_returns_the_classic_nine_combinations():
    result = set(letter_combinations("23"))
    assert result == {"ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"}


def test_letter_combinations_of_empty_string_returns_empty_list():
    assert letter_combinations("") == []


def test_letter_combinations_single_digit_returns_its_own_letters():
    assert set(letter_combinations("7")) == {"p", "q", "r", "s"}


def test_letter_combinations_result_count_matches_the_product_of_letter_counts():
    # digit 7 and 9 both map to 4 letters, so "79" should give 4*4=16 combinations.
    assert len(letter_combinations("79")) == 16


def test_generate_parentheses_n_three_returns_the_five_known_combinations():
    result = set(generate_parentheses(3))
    assert result == {"((()))", "(()())", "(())()", "()(())", "()()()"}


def test_generate_parentheses_n_one():
    assert generate_parentheses(1) == ["()"]


def test_generate_parentheses_every_result_is_balanced():
    for combo in generate_parentheses(4):
        balance = 0
        for ch in combo:
            balance += 1 if ch == "(" else -1
            assert balance >= 0  # never more closes than opens so far
        assert balance == 0  # fully balanced by the end


def test_generate_parentheses_result_count_matches_the_catalan_number():
    # Catalan(4) = 14
    assert len(generate_parentheses(4)) == 14


def test_generate_parentheses_rejects_non_positive_n():
    with pytest.raises(ValueError):
        generate_parentheses(0)
