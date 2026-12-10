from greedy.maximum_units_on_truck import maximum_units
from greedy.partition_labels import partition_labels


def test_maximum_units_basic_example():
    assert maximum_units([[1, 3], [2, 2], [3, 1]], 4) == 8


def test_maximum_units_takes_the_richest_type_first():
    # Greedy order: 5 boxes @10 (=50, truck now has 5 left), 4 boxes @7 (=28, truck now has 1
    # left), 1 box @5 (=5) -> 50 + 28 + 5 = 83.
    assert maximum_units([[5, 10], [2, 5], [4, 7]], 10) == 83


def test_maximum_units_truck_bigger_than_all_boxes():
    assert maximum_units([[2, 5], [3, 1]], 100) == 2 * 5 + 3 * 1


def test_maximum_units_truck_size_zero():
    assert maximum_units([[2, 5]], 0) == 0


def test_maximum_units_single_box_type():
    assert maximum_units([[10, 3]], 5) == 15


def test_partition_labels_basic_example():
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]


def test_partition_labels_all_distinct_letters_each_its_own_partition():
    assert partition_labels("abcd") == [1, 1, 1, 1]


def test_partition_labels_whole_string_is_one_partition():
    assert partition_labels("abacbc") == [6]


def test_partition_labels_empty_string():
    assert partition_labels("") == []


def test_partition_labels_single_character():
    assert partition_labels("a") == [1]


def test_partition_labels_lengths_sum_to_original_length():
    s = "eccbbbbdec"
    assert sum(partition_labels(s)) == len(s)
