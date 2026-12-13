import unittest
from solution import PriorityScheduler


class TestPriorityScheduler(unittest.TestCase):

    def test_pop_order_by_priority(self):
        s = PriorityScheduler()
        s.add_task(3, "low")
        s.add_task(1, "high")
        s.add_task(2, "mid")
        self.assertEqual(s.pop(), "high")
        self.assertEqual(s.pop(), "mid")
        self.assertEqual(s.pop(), "low")

    def test_same_priority_fifo(self):
        s = PriorityScheduler()
        s.add_task(5, "first")
        s.add_task(5, "second")
        s.add_task(5, "third")
        self.assertEqual(s.pop(), "first")
        self.assertEqual(s.pop(), "second")
        self.assertEqual(s.pop(), "third")

    def test_peek_does_not_remove(self):
        s = PriorityScheduler()
        s.add_task(2, "a")
        s.add_task(1, "b")
        self.assertEqual(s.peek(), "b")
        self.assertEqual(s.count(), 2)
        self.assertEqual(s.pop(), "b")
        self.assertEqual(s.count(), 1)

    def test_empty_scheduler(self):
        s = PriorityScheduler()
        self.assertTrue(s.is_empty())
        self.assertEqual(s.count(), 0)
        self.assertIsNone(s.peek())
        self.assertIsNone(s.pop())

    def test_interleaved_add_pop(self):
        s = PriorityScheduler()
        s.add_task(2, "a")
        s.add_task(1, "b")
        self.assertEqual(s.pop(), "b")
        s.add_task(0, "c")
        self.assertEqual(s.pop(), "c")
        self.assertEqual(s.pop(), "a")


if __name__ == "__main__":
    unittest.main()
