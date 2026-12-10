"""Maximum Units on a Truck (easy).

You're given box_types, a list of [number_of_boxes, units_per_box] pairs, and truck_size, the
maximum number of boxes the truck can hold. Each box of a given type carries the same number of
units. Return the maximum total number of units the truck can carry.

Greedy approach: since every box of a type carries a fixed number of units regardless of which
boxes are chosen, the only thing that matters is filling the truck's limited box capacity with the
highest-unit-per-box types first. Sort box types by units-per-box descending, then greedily take as
many boxes as possible from the richest type before moving to the next, until the truck is full or
every type is exhausted. Taking a lower-value box before a higher-value one is never better, since
swapping them one-for-one (same slot used) can only increase or hold constant the total.

Time: O(n log n) for the sort, O(n) for the greedy pass.
Space: O(1) beyond the sort.
"""

from __future__ import annotations


def maximum_units(box_types: list[list[int]], truck_size: int) -> int:
    remaining = truck_size
    total_units = 0

    for boxes, units_per_box in sorted(box_types, key=lambda box_type: box_type[1], reverse=True):
        if remaining <= 0:
            break
        taken = min(boxes, remaining)
        total_units += taken * units_per_box
        remaining -= taken

    return total_units
