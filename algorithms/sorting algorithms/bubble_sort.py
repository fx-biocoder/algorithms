def bubble_sort(array):
    for i in range(len(array) - 1):
        for j in range(i):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

    return array


my_list = [6, 20, 8, 19, 56, 23, 87, 41, 49, 53]
print(my_list)

sorted_array = bubble_sort(my_list)
print(sorted_array)
