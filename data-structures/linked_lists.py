from nodes import SinglyLinkedNode


class SimplyLinkedList:
    def __init__(self):
        self._head = None
        self._size = 0

    def get_size(self):
        return self._size

    def change_size_by(self, value):
        self._size += value

    def get_head(self):
        return self._head

    def set_head(self, node):
        self._head = node

    def is_empty(self):
        return self._head is None

    def prepend(self, data):
        new_node = SinglyLinkedNode(data)
        new_node.set_next(self.get_head())
        self.set_head(new_node)
        self.change_size_by(1)

    def append(self, data):
        new_node = SinglyLinkedNode(data)

        if self.is_empty():
            self.set_head(new_node)
            self.change_size_by(1)
            return

        current_node = self.get_head()

        while current_node.get_next():
            current_node = current_node.get_next()
        current_node.set_next(new_node)
        self.change_size_by(1)

    def delete(self, data):
        current_node = self.get_head()
        previous_node = None

        while current_node and current_node.get_data() != data:
            previous_node = current_node
            current_node = current_node.get_next()

        if not current_node:
            return False

        if not previous_node:
            new_head = current_node.get_next()
            self.set_head(new_head)
        else:
            new_next = current_node.get_next()
            previous_node.set_next(new_next)

        self.change_size_by(-1)

        return True

    def delete_at(self, index):
        if index > self._size - 1:
            return
        if index == 0:
            self.set_head(self.get_head().get_next())
        else:
            temp = 0
            node = self.get_head()
            while temp < index - 1:
                node = node.get_next()
                temp += 1
            node.set_next(node.get_next().get_next())
            self.change_size_by(-1)


    def find(self, value):
        current_node = self.get_head()
        while current_node:
            if current_node.get_data() == value:
                return current_node
            current_node = current_node.get_next()

        return None

    def print(self):
        current_node = self.get_head()
        while current_node:
            print(current_node.get_data(), end=" -> ")
            current_node = current_node.get_next()
        print("None")


my_list = SimplyLinkedList()
my_list.prepend(3)
my_list.prepend(2)
my_list.append(4)
my_list.append(5)
my_list.print()  # 2 -> 3 -> 4 -> 5 -> None
print(my_list.get_size()) # 4

my_list.delete(3)
my_list.print()  # 2 -> 4 -> 5 -> None
print(my_list.get_size()) # 3

print(my_list.find(4))

my_list.delete_at(1)
my_list.print() # 2 -> 5 -> None
print(my_list.get_size()) # 2