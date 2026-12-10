import unittest
import threading
import time
from queue import Full, Empty
from solution import BoundedQueue

class TestBoundedQueue(unittest.TestCase):
    def test_put_get_order(self):
        q = BoundedQueue(2)
        q.put('a')
        q.put('b')
        self.assertEqual(q.get(), 'a')
        self.assertEqual(q.get(), 'b')
        self.assertTrue(q.empty())

    def test_put_when_full_raises_full_if_no_block(self):
        q = BoundedQueue(1)
        q.put(1)
        with self.assertRaises(Full):
            q.put(2, block=False)

    def test_get_when_empty_raises_empty_if_no_block(self):
        q = BoundedQueue(2)
        with self.assertRaises(Empty):
            q.get(block=False)

    def test_blocking_put_resumes_after_get(self):
        q = BoundedQueue(1)
        q.put(1)
        result = []
        def producer():
            q.put(2)
            result.append('put')
        t = threading.Thread(target=producer)
        t.start()
        time.sleep(0.1)
        self.assertEqual(q.get(), 1)
        t.join(timeout=1)
        self.assertIn('put', result)
        self.assertEqual(q.get(), 2)

    def test_blocking_get_resumes_after_put(self):
        q = BoundedQueue(1)
        result = []
        def consumer():
            result.append(q.get())
        t = threading.Thread(target=consumer)
        t.start()
        time.sleep(0.1)
        q.put('x')
        t.join(timeout=1)
        self.assertEqual(result, ['x'])

    def test_timeout_put_raises_full(self):
        q = BoundedQueue(1)
        q.put(1)
        start = time.monotonic()
        with self.assertRaises(Full):
            q.put(2, timeout=0.1)
        elapsed = time.monotonic() - start
        self.assertGreaterEqual(elapsed, 0.1)
        self.assertLess(elapsed, 0.5)

    def test_timeout_get_raises_empty(self):
        q = BoundedQueue(1)
        start = time.monotonic()
        with self.assertRaises(Empty):
            q.get(timeout=0.1)
        elapsed = time.monotonic() - start
        self.assertGreaterEqual(elapsed, 0.1)
        self.assertLess(elapsed, 0.5)

if __name__ == '__main__':
    unittest.main()
