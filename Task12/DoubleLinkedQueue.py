class Node:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

    def __str__(self):
        return str(self.data)

from queue import Empty

class DoubleLinkedQueue:
    """Kolejka FIFO oparta na liście dwukierunkowej."""

    def __init__(self):
        # Wartownicy pozostają na obu końcach listy przez cały czas.
        self.head = Node()
        self.tail = Node(prev=self.head)
        self.head.next = self.tail

    def is_empty(self):
        return self.head.next is self.tail

    def put(self, data):
        last = self.tail.prev
        node = Node(data, next=self.tail, prev=last)
        last.next = node
        self.tail.prev = node

    def get(self):
        if self.is_empty():
            raise Empty("Kolejka jest pusta")

        first = self.head.next
        self.head.next = first.next
        first.next.prev = self.head
        return first.data
