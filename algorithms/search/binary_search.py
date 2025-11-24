# Works best for sorted arrays

def binary_search(item, array):
    list_size = len(array) - 1
    lower_index = 0
    upper_index = list_size

    while lower_index <= upper_index:
        middle_point = (lower_index + upper_index) // 2

        if array[middle_point] == item:
            return middle_point

        if item > array[middle_point]:
            lower_index = middle_point + 1
        else:
            upper_index = middle_point - 1

    if lower_index > upper_index:
        return None


my_list = sorted([6, 20, 8, 19, 56, 23, 87, 41, 49, 53])

result = binary_search(87, my_list)
print(result)
