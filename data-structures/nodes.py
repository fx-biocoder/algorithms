from typing import Any

type SimpleNode = SinglyLinkedNode | None
type DoubleNode = DoublyLinkedNode | None


class SinglyLinkedNode:
    def __init__(self, data: Any) -> None:
        self._data = data
        self._next: SimpleNode = None

    def get_data(self):
        return self._data

    def set_data(self, data: Any) -> None:
        self._data = data

    def get_next(self):
        return self._next

    def set_next(self, _next: SimpleNode) -> None:
        self._next = _next


class DoublyLinkedNode:
    def __init__(self, data):
        self._data = data
        self._previous: DoubleNode = None
        self._next: DoubleNode = None

    def get_data(self):
        return self._data

    def set_data(self, data: Any) -> None:
        self._data = data

    def get_previous(self):
        return self._previous

    def get_next(self):
        return self._next
