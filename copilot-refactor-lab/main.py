def bubble_sort(values):
    """Return a sorted copy of a list using bubble sort.

    Args:
        values: The sequence of comparable items to sort.

    Returns:
        A new list containing the items in ascending order.

    The original list is not modified.
    """
    numbers = values.copy()
    end = len(numbers)

    while end > 1:
        last_swap = 0

        for j in range(1, end):
            if numbers[j - 1] > numbers[j]:
                numbers[j - 1], numbers[j] = numbers[j], numbers[j - 1]
                last_swap = j

        if last_swap == 0:
            break

        end = last_swap

    return numbers


def sum_of_squares(numbers):
    """Return the sum of the squared values in an iterable.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)
