def is_sorted(array):
    return all(array[i] <= array[i+ 1] for i in range(len(array) - 1))

my_list = [6, 20, 8, 19, 56, 23, 87, 41, 49, 53]

print(is_sorted(my_list))
