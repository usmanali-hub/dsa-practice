# dsa-practice

Daily data structures and algorithms practice in Python: one problem a day, with the approach,
complexity and tests for every solution.

![CI](https://github.com/usmanali-hub/dsa-practice/actions/workflows/ci.yml/badge.svg)

## Run tests

```bash
pip install pytest
pytest
```

## Progress

| # | Topic | Problem | Approach | Time | Space |
|---|---|---|---|---|---|
| 1 | Arrays | [Two Sum](arrays/two_sum.py) | Hash map of seen values | O(n) | O(n) |
| 2 | Arrays | [Contains Duplicate](arrays/contains_duplicate.py) | Set with early exit | O(n) | O(n) |
| 3 | Arrays | [Best Time to Buy and Sell Stock](arrays/best_time_to_buy_sell_stock.py) | One pass, track lowest price | O(n) | O(1) |
| 4 | Arrays | [Maximum Subarray (Kadane)](arrays/maximum_subarray.py) | Extend or restart running sum | O(n) | O(1) |
| 5 | Arrays | [Move Zeroes](arrays/move_zeroes.py) | Two pointers, swap non-zeros forward | O(n) | O(1) |
| 6 | Arrays | [Product of Array Except Self](arrays/product_except_self.py) | Prefix and suffix products | O(n) | O(1) extra |
| 7 | Arrays | [Container With Most Water](arrays/container_with_most_water.py) | Two pointers, move the shorter side | O(n) | O(1) |
| 8 | Arrays | [Sort Colors](arrays/sort_colors.py) | Dutch national flag, three pointers | O(n) | O(1) |
| 9 | Strings | [Valid Palindrome](strings/valid_palindrome.py) | Two pointers, skip non-alphanumerics | O(n) | O(1) |
| 10 | Strings | [Longest Substring Without Repeating Characters](strings/longest_substring_no_repeat.py) | Sliding window with last-seen index | O(n) | O(k) |
| 11 | Strings | [Valid Anagram](strings/valid_anagram.py) | Character counts, fail fast on negative | O(n) | O(k) |
| 12 | Strings | [Group Anagrams](strings/group_anagrams.py) | Bucket by sorted-letters key | O(n·k log k) | O(n·k) |
| 13 | Strings | [Longest Common Prefix](strings/longest_common_prefix.py) | Shorten the first word until all match | O(S) | O(1) |
| 14 | Strings | [Valid Parentheses](strings/valid_parentheses.py) | Stack of open brackets | O(n) | O(n) |
| 15 | Strings | [Reverse Words in a String](strings/reverse_words.py) | Split on whitespace, reverse, join | O(n) | O(n) |
| 16 | Strings | [Is Subsequence](strings/is_subsequence.py) | Two pointers across the longer string | O(n) | O(1) |
| 17 | Hashing | [Subarray Sum Equals K](hashing/subarray_sum_equals_k.py) | Prefix sums with a count map | O(n) | O(n) |
| 18 | Hashing | [Longest Consecutive Sequence](hashing/longest_consecutive_sequence.py) | Set, count only from run starts | O(n) | O(n) |
| 19 | Hashing | [Top K Frequent Elements](hashing/top_k_frequent.py) | Count, then bucket by frequency | O(n) | O(n) |
| 20 | Hashing | [Isomorphic Strings](hashing/isomorphic_strings.py) | Two maps, one per direction | O(n) | O(k) |
| 21 | Hashing | [Contains Duplicate II](hashing/contains_duplicate_within_k.py) | Last-seen index per value | O(n) | O(n) |
| 22 | Hashing | [4Sum II](hashing/four_sum_count.py) | Meet in the middle: count pair sums | O(n²) | O(n²) |
| 23 | Hashing | [Intersection of Two Arrays II](hashing/intersect_two_arrays.py) | Count the shorter array, spend counts | O(n + m) | O(min(n, m)) |
| 24 | Hashing | [Contiguous Array](hashing/contiguous_array.py) | Running balance, first index per balance | O(n) | O(n) |
| 25 | Two pointers | [Squares of a Sorted Array](two_pointers/sorted_squares.py) | Fill from the back, larger absolute end first | O(n) | O(n) |
| 26 | Two pointers | [3Sum](two_pointers/three_sum.py) | Sort, fix one, sweep two pointers, skip duplicates | O(n²) | O(1) |
| 27 | Two pointers | [Two Sum II (sorted input)](two_pointers/two_sum_sorted.py) | Pointers from both ends, move the side that fixes the sum | O(n) | O(1) |
| 28 | Two pointers | [3Sum Closest](two_pointers/three_sum_closest.py) | Sort, fix one, sweep two pointers, track the best sum | O(n²) | O(1) |
| 29 | Two pointers | [Remove Duplicates from Sorted Array](two_pointers/remove_duplicates_sorted.py) | Slow write pointer, fast read pointer, copy on change | O(n) | O(1) |
| 30 | Two pointers | [Trapping Rain Water](two_pointers/trapping_rain_water.py) | Move the lower wall inward; its water level is already decided | O(n) | O(1) |
| 31 | Two pointers | [Container With Most Water](two_pointers/container_with_most_water.py) | Start widest, move the shorter wall inward | O(n) | O(1) |
| 32 | Two pointers | [Sort Colors](two_pointers/sort_colors.py) | Three regions with low, mid and high pointers (Dutch flag) | O(n) | O(1) |
| 33 | Sliding window | [Maximum Average Subarray I](sliding_window/max_average_subarray.py) | Fixed window: add the entering element, drop the leaving one | O(n) | O(1) |
| 34 | Sliding window | [Minimum Size Subarray Sum](sliding_window/min_size_subarray_sum.py) | Grow right until the sum reaches target, shrink left while it still does | O(n) | O(1) |
| 35 | Sliding window | [Best Time to Buy and Sell Stock](sliding_window/best_time_to_buy_sell_stock.py) | One pass tracking the lowest price so far; best sale is today minus that low | O(n) | O(1) |
| 36 | Sliding window | [Longest Substring Without Repeating Characters](sliding_window/longest_substring_no_repeat.py) | Variable window; on a repeat inside it, jump left past the earlier index | O(n) | O(k) |
| 37 | Sliding window | [Max Consecutive Ones III](sliding_window/max_consecutive_ones.py) | Window holding at most k zeros; shrink from the left when it holds more | O(n) | O(1) |
| 38 | Sliding window | [Minimum Window Substring](sliding_window/minimum_window_substring.py) | Grow until all needed characters are covered, then shrink while still covered | O(n) | O(k) |
| 39 | Sliding window | [Contains Duplicate II](sliding_window/contains_duplicate_ii.py) | Fixed window of the last k values in a set; drop the oldest as it slides | O(n) | O(k) |
| 40 | Sliding window | [Longest Repeating Character Replacement](sliding_window/longest_repeating_replacement.py) | Window valid while length minus its most frequent letter count is at most k | O(n) | O(1) |
| 41 | Stack / queue | [Valid Parentheses](stack_queue/valid_parentheses.py) | Stack of openers; each closer must match the top | O(n) | O(n) |
| 42 | Stack / queue | [Daily Temperatures](stack_queue/daily_temperatures.py) | Monotonic stack of days still waiting for a warmer one | O(n) | O(n) |
| 43 | Stack / queue | [Queue using Stacks](stack_queue/queue_using_stacks.py) | Inbox and outbox stacks; refill the outbox only when it is empty | O(1) amortised | O(n) |
| 44 | Stack / queue | [Evaluate Reverse Polish Notation](stack_queue/eval_rpn.py) | Operand stack; an operator pops right then left and pushes the result | O(n) | O(n) |
| 45 | Stack / queue | [Min Stack](stack_queue/min_stack.py) | Parallel stack of running minima, one entry per push | O(1) | O(n) |
| 46 | Stack / queue | [Largest Rectangle in Histogram](stack_queue/largest_rectangle_histogram.py) | Increasing-height stack; popping a bar fixes the widest rectangle it can anchor | O(n) | O(n) |
| 47 | Stack / queue | [Stack using Queues](stack_queue/stack_using_queues.py) | One queue; after each push rotate older items behind the new one | O(n) push, O(1) pop | O(n) |
| 48 | Stack / queue | [Next Greater Element II](stack_queue/next_greater_element_ii.py) | Monotonic stack over the array scanned twice to handle the wrap-around | O(n) | O(n) |
| 49 | Linked list | [Reverse Linked List](linked_list/reverse_list.py) | Re-point each node at its predecessor while saving the next node first | O(n) | O(1) |
| 50 | Linked list | [Remove Nth Node From End](linked_list/remove_nth_from_end.py) | Two pointers n apart with a dummy head; the gap locates the node before the target | O(n) | O(1) |
| 51 | Linked list | [Merge Two Sorted Lists](linked_list/merge_two_sorted_lists.py) | Dummy head and tail pointer; attach the smaller front node, then the leftover list | O(m + n) | O(1) |
| 52 | Linked list | [Linked List Cycle II](linked_list/linked_list_cycle_ii.py) | Floyd's tortoise and hare, then restart one pointer from the head to reach the entrance | O(n) | O(1) |
| 53 | Linked list | [Palindrome Linked List](linked_list/palindrome_linked_list.py) | Slow/fast pointers to the middle, reverse the second half, compare, then restore | O(n) | O(1) |
| 54 | Linked list | [Add Two Numbers](linked_list/add_two_numbers.py) | Digit-by-digit addition with a carry; loop while either list or the carry remains | O(max(m, n)) | O(1) |
| 55 | Linked list | [Middle of the Linked List](linked_list/middle_of_linked_list.py) | Slow and fast pointers; slow is at the middle when fast reaches the end | O(n) | O(1) |
| 56 | Linked list | [Reorder List](linked_list/reorder_list.py) | Find the middle, reverse the second half, then interleave the halves in place | O(n) | O(1) |
| 57 | Binary search | [Search Insert Position](binary_search/search_insert_position.py) | Leftmost index with value >= target using a half-open range | O(log n) | O(1) |
| 58 | Binary search | [Search in Rotated Sorted Array](binary_search/search_rotated_sorted_array.py) | At each step one half is sorted; keep the half that can contain the target | O(log n) | O(1) |
| 59 | Binary search | [Sqrt(x)](binary_search/integer_square_root.py) | Binary search for the largest r with r*r <= x over [1, x // 2]; exact integers, no floats | O(log x) | O(1) |
| 60 | Binary search | [First and Last Position](binary_search/first_last_position.py) | Two binary searches (first index >= target, first index > target); the target occupies the range between | O(log n) | O(1) |
| 61 | Binary search | [Find Minimum in Rotated Sorted Array](binary_search/find_min_rotated.py) | Compare mid with hi to discard the sorted half and converge on the inflection point | O(log n) | O(1) |
| 62 | Binary search | [Find Peak Element](binary_search/find_peak_element.py) | Follow the upward slope (nums[mid] < nums[mid+1]) to guarantee encountering a local maximum | O(log n) | O(1) |
| 63 | Binary search | [Single Element in a Sorted Array](binary_search/single_non_duplicate.py) | Binary search on even indices; a broken pair means the single element is at or before mid | O(log n) | O(1) |
| 64 | Binary search | [Median of Two Sorted Arrays](binary_search/median_two_sorted_arrays.py) | Binary search the partition of the shorter array so each side holds half the combined length | O(log(min(m, n))) | O(1) |
| 65 | Binary search | [Square Root with k Decimal Places](binary_search/sqrt_precision.py) | Binary search over scaled integers so truncation never involves a float comparison | O(log(x * 10^k)) | O(1) |
| 66 | Binary search | [Split Array Largest Sum](binary_search/split_array_largest_sum.py) | Binary search the answer itself; a greedy O(n) scan checks whether a candidate cap needs at most k pieces | O(n log(sum(nums))) | O(1) |
| 67 | Trees | [Validate Binary Search Tree](trees/validate_bst.py) | Recurse with inherited (low, high) bounds, not just a local parent/child check | O(n) | O(h) |
| 68 | Trees | [Lowest Common Ancestor of a Binary Tree](trees/lowest_common_ancestor.py) | Post-order recursion; a node is the LCA once p and q are found in different subtrees of it | O(n) | O(h) |
| 69 | Trees | [Zigzag Level Order Traversal](trees/level_order.py) | Plain BFS by level; reverse every other level's list in place | O(n) | O(n) |
| 70 | Trees | [Serialize and Deserialize Binary Tree](trees/serialize_deserialize.py) | Pre-order traversal with a '#' marker for missing children, rebuilt by consuming the same sequence recursively | O(n) | O(n) |
| 71 | Trees | [Diameter of Binary Tree](trees/diameter_of_binary_tree.py) | One post-order pass; the diameter through each node is left height + right height, tracked as a running max | O(n) | O(h) |
| 72 | Trees | [Path Sum II](trees/path_sum_ii.py) | DFS with a backtracked running path; a leaf whose remaining target hits zero records a copy of the path | O(n^2) worst case | O(h) |
| 73 | Trees | [Kth Smallest Element in a BST](trees/kth_smallest_in_bst.py) | Inorder traversal with an explicit stack, stopping as soon as the count reaches k | O(h + k) | O(h) |
| 74 | Trees | [Binary Tree Right Side View](trees/right_side_view.py) | BFS by level; the last node visited in each level is the rightmost one | O(n) | O(w) |
| 75 | Graphs | [Number of Islands](graphs/number_of_islands.py) | Iterative flood fill (explicit stack, not recursion) marks each connected land group visited | O(rows * cols) | O(rows * cols) |
| 76 | Graphs | [Course Schedule](graphs/course_schedule.py) | Kahn's algorithm: BFS topological sort by in-degree; leftover unprocessed nodes mean a cycle | O(V + E) | O(V + E) |
| 77 | Graphs | [Clone Graph](graphs/clone_graph.py) | DFS recording each clone before recursing into its neighbors, so a cycle reuses it instead of looping | O(V + E) | O(V) |
| 78 | Graphs | [Network Delay Time](graphs/network_delay_time.py) | Dijkstra's algorithm with a min-heap; the answer is the largest finalized distance once every reachable node is settled | O(E log V) | O(V + E) |
| 79 | Graphs | [Find if Path Exists in Graph](graphs/find_path_exists.py) | Union-find: union every edge's endpoints, then check source and destination share a root | O((V+E) * alpha(V)) | O(V) |
| 80 | Graphs | [Pacific Atlantic Water Flow](graphs/pacific_atlantic.py) | Flood fill backwards (uphill) from each ocean's border cells; the answer is cells reached by both | O(rows * cols) | O(rows * cols) |
| 81 | Graphs | [Rotting Oranges](graphs/rotting_oranges.py) | Multi-source BFS layer-by-layer; track remaining fresh oranges and elapsed minutes | O(rows * cols) | O(rows * cols) |
| 82 | Graphs | [Surrounded Regions](graphs/surrounded_regions.py) | Boundary-connected flood fill: protect border-connected 'O's, flip surrounded regions to 'X' | O(rows * cols) | O(rows * cols) |
| 83 | Heaps | [Last Stone Weight](heaps/last_stone_weight.py) | Max-heap (negated min-heap) of stone weights; repeatedly smash the two heaviest together | O(n log n) | O(n) |
| 84 | Heaps | [Kth Largest Element in an Array](heaps/kth_largest_element.py) | Bounded min-heap of size k; the root after scanning everything is the kth largest | O(n log k) | O(k) |
| 85 | Heaps | [Top K Frequent Elements](heaps/top_k_frequent.py) | Count frequencies, then a bounded min-heap of size k keyed by (frequency, value) | O(n log k) | O(n) |
| 86 | Heaps | [Merge K Sorted Lists](heaps/merge_k_sorted_lists.py) | Min-heap of one head node per list, keyed by (value, list index) to avoid comparing nodes directly | O(n log k) | O(k) |
| 87 | Heaps | [K Closest Points to Origin](heaps/k_closest_points.py) | Bounded max-heap of size k on negated squared distance; skips the sqrt entirely | O(n log k) | O(k) |
| 88 | Heaps | [Task Scheduler](heaps/task_scheduler.py) | Max-heap of remaining counts, scheduled in rounds of size n+1 so the most frequent task always runs first | O(total log 26) | O(26) |
| 89 | Heaps | [Find Median from Data Stream](heaps/find_median_from_stream.py) | Two balanced heaps - a max-heap of the smaller half, a min-heap of the larger half - keep the median at the top | O(log n) add, O(1) median | O(n) |
| 90 | Heaps | [Reorganize String](heaps/reorganize_string.py) | Max-heap on character counts; pop the two most frequent each round so no two adjacent characters match | O(n log k) | O(k) |
| 91 | Recursion/Backtracking | [Subsets](recursion_backtracking/subsets.py) | Branch include/exclude at each index, recording every prefix as a valid subset along the way | O(n * 2^n) | O(n) |
| 92 | Recursion/Backtracking | [Word Search](recursion_backtracking/word_search.py) | DFS from every matching start cell; mark/restore each cell around the recursive call so a path never reuses a cell | O(rows * cols * 4^len) | O(len) |
| 93 | Recursion/Backtracking | [Permutations](recursion_backtracking/permutations.py) | Backtracking with a "used" set; record the full ordering once it reaches target length | O(n * n!) | O(n) |
| 94 | Recursion/Backtracking | [Combination Sum](recursion_backtracking/combination_sum.py) | Backtracking over sorted candidates with a non-decreasing start index, allowing reuse; breaks early once a candidate exceeds the remaining target | O(n^(target/min)) | O(target/min) |
| 95 | Recursion/Backtracking | [Palindrome Partitioning](recursion_backtracking/palindrome_partitioning.py) | Backtrack over cut points, only recursing into prefixes that are themselves palindromes | O(n * 2^n) | O(n) |
| 96 | Recursion/Backtracking | [N-Queens](recursion_backtracking/n_queens.py) | One queen per row; O(1) column/diagonal conflict checks via three tracking sets | O(n!) | O(n) |
| 97 | Recursion/Backtracking | [Letter Combinations of a Phone Number](recursion_backtracking/letter_combinations.py) | Backtrack one digit at a time over each digit's keypad letters | O(4^n) | O(n) |
| 98 | Recursion/Backtracking | [Generate Parentheses](recursion_backtracking/generate_parentheses.py) | Backtrack tracking open/close counts; only close when it wouldn't exceed opens so far | O(Catalan(n)) | O(n) |
| 99 | Dynamic Programming | [Climbing Stairs](dynamic_programming/climbing_stairs.py) | Bottom-up DP: ways to reach step i is ways to reach i-1 plus ways to reach i-2 (Fibonacci recurrence), kept as two rolling variables | O(n) | O(1) |
| 100 | Dynamic Programming | [Coin Change](dynamic_programming/coin_change.py) | Bottom-up DP over every amount 0..target; each amount's answer reuses the already-solved answer for amount minus each coin | O(amount * coins) | O(amount) |
| 101 | Dynamic Programming | [House Robber](dynamic_programming/house_robber.py) | Bottom-up DP: best total at house i is max(skip it, rob it + best total two houses back) | O(n) | O(1) |
| 102 | Dynamic Programming | [Longest Increasing Subsequence](dynamic_programming/longest_increasing_subsequence.py) | Bottom-up DP: dp[i] is the longest increasing subsequence ending at i, built from every earlier smaller element's dp value | O(n^2) | O(n) |
| 103 | Dynamic Programming | [Maximum Subarray](dynamic_programming/maximum_subarray.py) | Kadane's algorithm: best sum ending here is max(start fresh, extend the previous best) | O(n) | O(1) |
| 104 | Dynamic Programming | [Unique Paths](dynamic_programming/unique_paths.py) | 2D grid DP collapsed to one rolling row: ways to reach a cell is ways from above plus ways from the left | O(m*n) | O(n) |
| 105 | Dynamic Programming | [Word Break](dynamic_programming/word_break.py) | Bottom-up DP: dp[i] is true if the prefix of length i can be fully segmented into dictionary words | O(n^2) | O(n) |
| 106 | Dynamic Programming | [0/1 Knapsack](dynamic_programming/knapsack.py) | Bottom-up DP over capacity, rolling array updated backwards per item so each item is used at most once | O(items*capacity) | O(capacity) |
| 107 | Greedy | [Assign Cookies](greedy/assign_cookies.py) | Sort both lists; give the smallest sufficient cookie to the least-greedy unsatisfied child | O(n log n + m log m) | O(1) |
| 108 | Greedy | [Jump Game](greedy/jump_game.py) | Track the furthest reachable index while scanning left to right; fail only if the current index outruns it | O(n) | O(1) |
| 109 | Greedy | [Lemonade Change](greedy/lemonade_change.py) | Track only $5/$10 counts on hand; for $15 change, break a $10+$5 before three $5s to stay maximally flexible | O(n) | O(1) |
| 110 | Greedy | [Gas Station](greedy/gas_station.py) | One pass tracking running surplus; any station where it goes negative rules out every start up to and including it | O(n) | O(1) |
| 111 | Greedy | [Maximum Units on a Truck](greedy/maximum_units_on_truck.py) | Sort box types by units-per-box descending, fill truck capacity from the richest type down | O(n log n) | O(1) |
| 112 | Greedy | [Partition Labels](greedy/partition_labels.py) | Track each letter's last occurrence; close a partition the moment the scan reaches the furthest last-occurrence seen so far | O(n) | O(1) |
| 113 | Greedy | [Best Time to Buy and Sell Stock II](greedy/best_time_to_buy_and_sell_stock_ii.py) | Sum every positive day-to-day price increase | O(n) | O(1) |
| 114 | Greedy | [Task Scheduler](greedy/task_scheduler.py) | Frame the schedule around the most frequent task's cooldown windows, falling back to total task count when enough distinct tasks fill every slot | O(t) | O(1) |
| 115 | Arrays | [Majority Element](arrays/majority_element.py) | Boyer-Moore voting: track one candidate and a count, swap candidates when the count hits zero | O(n) | O(1) |
| 116 | Arrays | [3Sum](arrays/three_sum.py) | Sort, fix each element as the smallest of a triplet, two-pointer sweep over the rest with duplicate-skipping | O(n^2) | O(1) |
| 117 | Arrays | [Missing Number](arrays/missing_number.py) | Gauss sum formula minus the actual array sum | O(n) | O(1) |
| 118 | Arrays | [Subarray Sum Equals K](arrays/subarray_sum_equals_k.py) | Running prefix sum with a hash map of prefix-sum counts | O(n) | O(n) |
| 119 | Arrays | [Plus One](arrays/plus_one.py) | Walk digits from the end, carrying until a digit is less than 9 | O(n) | O(1) |
| 120 | Arrays | [Rotate Array](arrays/rotate_array.py) | Triple reversal: reverse all, reverse first k, reverse the rest | O(n) | O(1) |
