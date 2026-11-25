from queue import Empty, Full
from random import randrange

class RandomQueue:
    """Kolejka losowa z opcjonalnym limitem pojemności."""

    def __init__(self, size=None):
        if size is not None and size <= 0:
            raise ValueError("Pojemność kolejki musi być dodatnia")

        self._capacity = size
        self._items = [] if size is None else [None] * size
        self._size = 0

    def insert(self, item):
        if self.is_full():
            raise Full("Kolejka jest pełna")

        if self._capacity is None:
            self._items.append(item)
            self._size += 1
        else:
            index = self._size
            self._size += 1
            self._items[index] = item

    def remove(self):
        if self.is_empty():
            raise Empty("Kolejka jest pusta")

        index = randrange(self._size)
        last = self._size - 1
        item = self._items[index]
        # Ostatni element wypełnia lukę po wylosowanym elemencie.
        self._items[index] = self._items[last]
        if self._capacity is None:
            self._items.pop()
        else:
            self._items[last] = None
        self._size = last
        return item

    def is_empty(self):
        return self._size == 0

    def is_full(self):
        return self._size == self._capacity

    def clear(self):
        """Opróżnia kolejkę. Z limitem tablica zachowuje referencje do nadpisania."""
        self._size = 0
        if self._capacity is None:
            self._items.clear()
