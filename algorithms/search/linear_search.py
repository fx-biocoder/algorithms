# Works best for unsorted arrays

def find_item(item, array):
    for i in range(0, len(array)):
        if item == array[i]:
            return i

    return None


my_list = [6, 20, 8, 19, 56, 23, 87, 41, 49, 53]

item_index = find_item(23, my_list)
print(item_index)

non_existent_item = find_item(1, my_list)
print(non_existent_item)
