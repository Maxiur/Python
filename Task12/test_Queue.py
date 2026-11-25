import unittest
from queue import Empty

from DoubleLinkedQueue import DoubleLinkedQueue

class DoubleLinkedDoubleLinkedQueueTests(unittest.TestCase):
    def test_get_on_empty_queue(self):
        queue = DoubleLinkedQueue()
        self.assertTrue(queue.is_empty())
        with self.assertRaises(Empty):
            queue.get()

    def test_removing_only_element_empties_queue(self):
        queue = DoubleLinkedQueue()
        queue.put(None)
        self.assertFalse(queue.is_empty())
        self.assertIsNone(queue.get())
        self.assertTrue(queue.is_empty())
        with self.assertRaises(Empty):
            queue.get()

    def test_fifo_and_reuse_after_emptying(self):
        queue = DoubleLinkedQueue()
        queue.put("a")
        queue.put("b")
        self.assertEqual(queue.get(), "a")
        queue.put("c")
        self.assertEqual(queue.get(), "b")
        self.assertEqual(queue.get(), "c")
        self.assertTrue(queue.is_empty())

        queue.put("d")
        self.assertEqual(queue.get(), "d")
        self.assertTrue(queue.is_empty())


if __name__ == "__main__":
    unittest.main()
