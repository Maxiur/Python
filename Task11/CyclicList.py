class ListNode:
    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return str(self.val)


class CyclicList(ListNode):
    def __init__(self):
        # używamy dummy'ego aby zmniejszyc skomplikowanie struktury przy np. usuwaniu elementów do zera
        self.dummy = ListNode("DUMMY_HEAD")
        self.dummy.next = self.dummy
        self.tail = self.dummy # wskazuje na ostatni prawdziwy element

    def is_empty(self):
        return self.tail == self.dummy

    def insert_head(self, node):
        node.next = self.dummy.next
        self.dummy.next = node

        # lista była pusta -> nowy element staje się też ogonem
        if self.is_empty():
            self.tail = node

    def insert_tail(self, node):
        node.next = self.dummy
        self.tail.next = node
        self.tail = node

    def search(self, data):   # zwraca node lub None
        current = self.dummy.next
        while current != self.dummy:
            if current.val == data:
                return current
            current = current.next

        return None

    def remove(self, node):
        if node is None or node == self.dummy:
            return

        prev = self.dummy
        while prev.next != self.dummy:
            if prev.next == node:
                prev.next = node.next
                # wycięliśmy ogon -> cofamy wskaźnik na poprzednika
                if node == self.tail:
                    self.tail = prev
                node.next = None
                return
            prev = prev.next

    # scalanie dwóch list cyklicznych w czasie O(1)
    def join(self, other):
        if other.is_empty() or self is other:
            return

        # 4 przepięcia wskaźników w czasie O(1):
        self.tail.next = other.dummy.next  # 1. ogon A łapie pierwszy element B
        other.tail.next = self.dummy  # 2. ogon B zamyka koło do DUMMY_A
        self.tail = other.tail  # 3. nowy ogon A to stary ogon B
        other.clear()  # 4. B staje się pustą wydmuszką

    def clear(self): # czyszczenie listy
        self.dummy.next = self.dummy
        self.tail = self.dummy

    def __iter__(self):
        current = self.dummy.next
        while current != self.dummy:
            yield current.val
            current = current.next

    def __str__(self):
        items = []
        current = self.dummy.next
        while current != self.dummy:
            items.append(str(current.val))
            current = current.next
        return f"DUMMY -> {' -> '.join(items)} -> (DUMMY) [tail={self.tail.data}]"
