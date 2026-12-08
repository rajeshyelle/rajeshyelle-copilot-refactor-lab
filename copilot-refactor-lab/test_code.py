import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
        ([42], [42]),
        ([2, 1, 3, 1], [1, 1, 2, 3]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_modify_input():
    values = [5, 1, 4]

    bubble_sort(values)

    assert values == [5, 1, 4]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-1, -2, -3], 14),
        ([], 0),
        ((1, 2, 4), 21),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
