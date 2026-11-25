import unittest
from queue import Empty, Full
from unittest.mock import call, patch

from RandomQueue import RandomQueue


class RandomQueueTests(unittest.TestCase):
    def test_remove_from_empty_queue(self):
        for size in (None, 3):
            with self.subTest(size=size):
                queue = RandomQueue(size)
                self.assertTrue(queue.is_empty())
                self.assertFalse(queue.is_full())
                with self.assertRaises(Empty):
                    queue.remove()

    def test_remove_uses_random_index_and_keeps_remaining_items(self):
        for size in (None, 4):
            with self.subTest(size=size):
                queue = RandomQueue(size)
                for item in ("a", None, "a", "b"):
                    queue.insert(item)

                with patch("RandomQueue.randrange", side_effect=[1, 1, 1, 0]) as draw:
                    self.assertIsNone(queue.remove())
                    self.assertEqual(queue.remove(), "b")
                    self.assertEqual(queue.remove(), "a")
                    self.assertEqual(queue.remove(), "a")
                    self.assertEqual(draw.call_args_list, [call(4), call(3), call(2), call(1)])

                self.assertTrue(queue.is_empty())

    def test_full_queue_accepts_insert_after_removal(self):
        queue = RandomQueue(size=1)
        queue.insert("first")
        self.assertTrue(queue.is_full())
        with self.assertRaises(Full):
            queue.insert("overflow")

        self.assertEqual(queue.remove(), "first")
        self.assertFalse(queue.is_full())
        queue.insert("second")
        self.assertTrue(queue.is_full())
        self.assertEqual(queue.remove(), "second")

    def test_clear_allows_reuse(self):
        for size in (None, 2):
            with self.subTest(size=size):
                queue = RandomQueue(size)
                queue.insert("old")
                queue.insert("also old")
                self.assertEqual(queue.is_full(), size is not None)
                queue.clear()
                queue.clear()

                self.assertTrue(queue.is_empty())
                self.assertFalse(queue.is_full())
                with self.assertRaises(Empty):
                    queue.remove()

                queue.insert("new")
                self.assertEqual(queue.remove(), "new")
                self.assertTrue(queue.is_empty())

    def test_capacity_must_be_positive(self):
        for size in (0, -1):
            with self.subTest(size=size):
                with self.assertRaises(ValueError):
                    RandomQueue(size=size)


if __name__ == "__main__":
    unittest.main()
