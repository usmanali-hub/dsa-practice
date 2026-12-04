"""Letter Combinations of a Phone Number (medium).

Given a string of digits 2-9, return every possible letter combination the digits could represent
on a phone keypad, in any order.

Approach: backtracking one digit at a time - at each position, try every letter the current digit
maps to, append it, recurse into the rest of the digits, then remove it before trying the next
letter. No "undo" bookkeeping beyond the one append/pop is needed (unlike word search or N-Queens)
because nothing here is shared state to protect - each digit's letter choices are independent of
every other digit's. Time O(4^n) worst case (digits 7 and 9 map to 4 letters each), space O(n) for
the recursion stack.
"""

from __future__ import annotations

_KEYPAD = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


def letter_combinations(digits: str) -> list[str]:
    if not digits:
        return []
    result: list[str] = []
    current: list[str] = []

    def backtrack(index: int) -> None:
        if index == len(digits):
            result.append("".join(current))
            return
        for letter in _KEYPAD[digits[index]]:
            current.append(letter)
            backtrack(index + 1)
            current.pop()

    backtrack(0)
    return result
