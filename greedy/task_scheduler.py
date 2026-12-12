"""Task Scheduler (medium).

Given a list of CPU tasks (each represented by a letter) and a cooldown n, meaning the same task
letter must be separated by at least n other tasks or idle slots, return the minimum number of time
units needed to finish all tasks (the CPU can sit idle in a slot if nothing else is schedulable).

Greedy approach: the bottleneck is always the single most frequent task. If it appears
`max_count` times, it forces `max_count - 1` "cooldown windows" of length `n + 1` each (run it,
then wait for `n` slots before it can run again), plus one final slot for its last run:

    (max_count - 1) * (n + 1) + max_count

Any task tied with the max frequency adds exactly one more required slot each (one per repeat of
the most frequent task), since it can always be placed within an otherwise-idle cooldown window
without extending it - so count how many distinct tasks reach `max_count` and add that in.

That lower bound can't always be achieved by frame count alone: if there are enough *distinct*
tasks to fill every cooldown window without idling, the true answer is simply `len(tasks)` (no
idle slots needed at all). So the answer is the max of the two.

Time: O(t) where t is the number of tasks, to count frequencies.
Space: O(1) (at most 26 distinct uppercase task letters).
"""

from __future__ import annotations

from collections import Counter


def least_interval(tasks: list[str], n: int) -> int:
    if not tasks:
        return 0

    counts = Counter(tasks)
    max_count = max(counts.values())
    num_at_max = sum(1 for count in counts.values() if count == max_count)

    frame_based = (max_count - 1) * (n + 1) + num_at_max
    return max(frame_based, len(tasks))
