import unittest
from solution import CircularBuffer

class TestCircularBuffer(unittest.TestCase):
    def test_append_and_pop(self):
        cb = CircularBuffer(3)
        cb.append(1)
        cb.append(2)
        cb.append(3)
        self.assertEqual(cb.pop(), 1)
        self.assertEqual(cb.pop(), 2)
        self.assertEqual(cb.pop(), 3)
        self.assertTrue(cb.is_empty())

    def test_overwrite_when_full(self):
        cb = CircularBuffer(2)
        cb.append('a')
        cb.append('b')
        cb.append('c')  # overwrites 'a'
        self.assertEqual(cb.pop(), 'b')
        self.assertEqual(cb.pop(), 'c')
        self.assertTrue(cb.is_empty())

    def test_pop_empty_raises(self):
        cb = CircularBuffer(2)
        with self.assertRaises(IndexError):
            cb.pop()

    def test_peek(self):
        cb = CircularBuffer(3)
        cb.append(10)
        cb.append(20)
        self.assertEqual(cb.peek(), 10)
        self.assertEqual(cb.pop(), 10)
        self.assertEqual(cb.peek(), 20)

    def test_size_and_full(self):
        cb = CircularBuffer(2)
        self.assertTrue(cb.is_empty())
        cb.append(1)
        self.assertFalse(cb.is_full())
        self.assertEqual(cb.size(), 1)
        cb.append(2)
        self.assertTrue(cb.is_full())
        self.assertEqual(cb.size(), 2)

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            CircularBuffer(0)
        with self.assertRaises(ValueError):
            CircularBuffer(-1)

if __name__ == '__main__':
    unittest.main()
