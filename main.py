

def bubble_sort(values):
    """Return a new list containing values sorted in ascending order."""
    # This bubble_sort function has been refactored.
    sorted_values = list(values)

    for unsorted_end in range(len(sorted_values) - 1, 0, -1):
        swapped = False

        for i in range(unsorted_end):
            if sorted_values[i] > sorted_values[i + 1]:
                sorted_values[i], sorted_values[i + 1] = (
                    sorted_values[i + 1],
                    sorted_values[i],
                )
                swapped = True

        if not swapped:
            break

    return sorted_values


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers."""
    # This sum_of_squares function has been simplified.
    return sum(n * n for n in numbers)


if __name__ == "__main__":
    print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))
