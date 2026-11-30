"""Merge K Sorted Lists (medium/hard border, listed medium here).

Given k singly-linked lists, each sorted in ascending order, merge them all into one sorted list.

Approach: a min-heap holding at most one (value, list-index, node) entry per input list at a time.
Pop the smallest, append its node to the result, and push that list's next node if it has one.
Comparing by (value, list-index) rather than the node itself avoids Python trying (and failing) to
compare two ListNode objects when their values tie. Time O(n log k) for n total nodes across k
lists, space O(k) for the heap.
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def to_linked_list(values: list[int]) -> ListNode | None:
    head: ListNode | None = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(node: ListNode | None) -> list[int]:
    values = []
    while node is not None:
        values.append(node.val)
        node = node.next
    return values


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    import heapq

    heap: list[tuple[int, int, ListNode]] = []
    for i, node in enumerate(lists):
        if node is not None:
            heapq.heappush(heap, (node.val, i, node))

    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next is not None:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
