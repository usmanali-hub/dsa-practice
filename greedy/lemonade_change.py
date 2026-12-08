"""Lemonade Change (easy).

Lemonade costs $5. Customers queue up, each paying with a $5, $10, or $20
bill, one at a time. You start with no change and must give each customer
the correct change (their payment minus $5) using only bills collected from
earlier customers (you cannot break your own $20s). Return whether every
customer can be given correct change in order.

Greedy approach: track only how many $5 and $10 bills are on hand (a $20
bill is useless as change here, since the smallest amount ever owed is $5
and a $20 can't make exact change for that alone without smaller bills, so
there's no reason to track how many $20s you're holding).

- Paid with $5: no change owed, just bank it.
- Paid with $10: owed $5; must use one $5 bill. No choice here, so if there
  isn't one, fail immediately.
- Paid with $20: owed $15; prefer one $10 + one $5 over three $5s whenever
  possible. This is the greedy step - spending the $10 now is always at
  least as good as saving it, since a $10 bill is *only* ever useful as
  part of $15 change, while a $5 bill is useful for both $5 and $15 change.
  Keeping $5s in reserve is strictly more flexible, so break the $10 first.

Time: O(n), one pass over the customers.
Space: O(1).
"""

from __future__ import annotations


def lemonade_change(bills: list[int]) -> bool:
    fives = 0
    tens = 0

    for bill in bills:
        if bill == 5:
            fives += 1
        elif bill == 10:
            if fives == 0:
                return False
            fives -= 1
            tens += 1
        else:  # bill == 20
            if tens > 0 and fives > 0:
                tens -= 1
                fives -= 1
            elif fives >= 3:
                fives -= 3
            else:
                return False
    return True
