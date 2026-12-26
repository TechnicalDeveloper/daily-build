import unittest
from solution import CircularBuffer

class TestCircularBuffer(unittest.TestCase):
    def test_append_and_pop(self):
        buf = CircularBuffer(3)
        buf.append(1)
        buf.append(2)
        buf.append(3)
        self.assertEqual(len(buf), 3)
        self.assertEqual(buf.pop(), 1)
        self.assertEqual(buf.pop(), 2)
        self.assertEqual(buf.pop(), 3)
        self.assertTrue(buf.is_empty())

    def test_overwrite_when_full(self):
        buf = CircularBuffer(3)
        for x in [1, 2, 3, 4]:
            buf.append(x)
        self.assertTrue(buf.is_full())
        self.assertEqual(len(buf), 3)
        self.assertEqual(buf.pop(), 2)
        self.assertEqual(buf.pop(), 3)
        self.assertEqual(buf.pop(), 4)
        self.assertTrue(buf.is_empty())

    def test_empty_pop_raises_index_error(self):
        buf = CircularBuffer(2)
        with self.assertRaises(IndexError):
            buf.pop()
        with self.assertRaises(IndexError):
            buf.peek()

    def test_peek_does_not_remove(self):
        buf = CircularBuffer(2)
        buf.append(10)
        self.assertEqual(buf.peek(), 10)
        self.assertEqual(len(buf), 1)
        self.assertEqual(buf.pop(), 10)

    def test_capacity_one(self):
        buf = CircularBuffer(1)
        self.assertTrue(buf.is_empty())
        buf.append(1)
        self.assertTrue(buf.is_full())
        self.assertEqual(buf.pop(), 1)
        self.assertTrue(buf.is_empty())
        buf.append(2)
        buf.append(3)
        self.assertEqual(buf.pop(), 3)

if __name__ == '__main__':
    unittest.main()
