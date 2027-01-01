import unittest
from solution import CircularBuffer


class CircularBufferTest(unittest.TestCase):

    def test_append_increases_length_until_capacity(self):
        buf = CircularBuffer(3)
        self.assertEqual(len(buf), 0)
        buf.append('a')
        buf.append('b')
        self.assertEqual(len(buf), 2)
        buf.append('c')
        self.assertEqual(len(buf), 3)

    def test_pop_returns_items_in_fifo_order(self):
        buf = CircularBuffer(3)
        for x in (1, 2, 3):
            buf.append(x)
        self.assertEqual(buf.pop(), 1)
        self.assertEqual(buf.pop(), 2)
        self.assertEqual(buf.pop(), 3)
        self.assertEqual(len(buf), 0)

    def test_overwrite_when_full_keeps_length_constant(self):
        buf = CircularBuffer(3)
        for x in (1, 2, 3, 4, 5):
            buf.append(x)
        self.assertEqual(len(buf), 3)
        self.assertEqual(list(buf), [3, 4, 5])
        self.assertEqual(buf.pop(), 3)

    def test_iteration_yields_logical_fifo_order(self):
        buf = CircularBuffer(4)
        for x in (10, 20, 30):
            buf.append(x)
        self.assertEqual(list(buf), [10, 20, 30])
        buf.append(40)
        buf.pop()
        buf.append(50)
        self.assertEqual(list(buf), [20, 30, 40, 50])

    def test_pop_empty_raises_index_error(self):
        buf = CircularBuffer(2)
        with self.assertRaises(IndexError):
            buf.pop()

    def test_single_capacity_buffer_overwrites_itself(self):
        buf = CircularBuffer(1)
        buf.append('first')
        buf.append('second')
        self.assertEqual(len(buf), 1)
        self.assertEqual(buf.pop(), 'second')
        with self.assertRaises(IndexError):
            buf.pop()

    def test_rejects_non_positive_capacity(self):
        with self.assertRaises(ValueError):
            CircularBuffer(0)
        with self.assertRaises(ValueError):
            CircularBuffer(-1)
        with self.assertRaises(TypeError):
            CircularBuffer(2.5)


if __name__ == '__main__':
    unittest.main()
