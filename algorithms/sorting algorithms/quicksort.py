def partition(array, first, last):
    pivot_value = array[first]

    lower = first + 1
    upper = last

    done = False

    while not done:
        while lower <= upper and array[lower] <= pivot_value:
            lower += 1

        while array[upper] >= pivot_value and upper >= lower:
            upper -= 1

        if upper < lower:
            done = True
        else:
            temp = array[lower]
            array[lower] = array[upper]
            array[upper] = temp

    temp = array[first]
    array[first] = array[upper]
    array[upper] = temp

    return upper


def quick_sort(array, first, last):
    if first < last:
        pivot_index = partition(array, first, last)
        quick_sort(array, first, pivot_index - 1)
        quick_sort(array, pivot_index + 1, last)


my_list = [6, 20, 8, 19, 56, 23, 87, 41, 49, 53]
print(f"Original list: {my_list}")

quick_sort(my_list, 0, len(my_list) - 1)
print(f"Sorted list: {my_list}")
