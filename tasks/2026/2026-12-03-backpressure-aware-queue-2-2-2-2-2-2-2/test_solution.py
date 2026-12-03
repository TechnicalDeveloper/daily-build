import unittest
import queue
import threading
import time
from solution import BoundedQueue

class TestBoundedQueue(unittest.TestCase):

    def setUp(self):
        self.q = BoundedQueue(2)

    def test_basic_put_get(self):
        self.q.put(1)
        self.q.put(2)
        self.assertEqual(self.q.qsize(), 2)
        self.assertEqual(self.q.get(), 1)
        self.assertEqual(self.q.get(), 2)
        self.assertTrue(self.q.empty())
        self.assertFalse(self.q.full())

    def test_non_blocking_put_raises_full(self):
        self.q.put(1)
        self.q.put(2)
        with self.assertRaises(queue.Full):
            self.q.put(3, block=False)
        self.assertEqual(self.q.qsize(), 2)

    def test_non_blocking_get_raises_empty(self):
        with self.assertRaises(queue.Empty):
            self.q.get(block=False)
        self.assertEqual(self.q.qsize(), 0)

    def test_put_timeout(self):
        self.q.put(1)
        self.q.put(2)
        start = time.monotonic()
        with self.assertRaises(queue.Full):
            self.q.put(3, timeout=0.2)
        elapsed = time.monotonic() - start
        self.assertGreaterEqual(elapsed, 0.2 - 0.01)
        self.assertEqual(self.q.qsize(), 2)

    def test_get_timeout(self):
        start = time.monotonic()
        with self.assertRaises(queue.Empty):
            self.q.get(timeout=0.2)
        elapsed = time.monotonic() - start
        self.assertGreaterEqual(elapsed, 0.2 - 0.01)
        self.assertEqual(self.q.qsize(), 0)

    def test_blocking_put_until_space(self):
        q = BoundedQueue(2)
        q.put(1)
        q.put(2)
        results = []

        def producer():
            try:
                q.put(3, timeout=0.5)
                results.append("put")
            except queue.Full:
                results.append("full")

        def consumer():
            time.sleep(0.1)
            _ = q.get()

        t1 = threading.Thread(target=producer)
        t2 = threading.Thread(target=consumer)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        self.assertEqual(results, ["put"])
        self.assertEqual(q.qsize(), 2)  # one was consumed, then producer added one, so still 2

    def test_blocking_get_until_item(self):
        q = BoundedQueue(2)
        results = []

        def consumer():
            try:
                v = q.get(timeout=0.5)
                results.append(v)
            except queue.Empty:
                results.append("empty")

        def producer():
            time.sleep(0.1)
            q.put(42)

        t1 = threading.Thread(target=consumer)
        t2 = threading.Thread(target=producer)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        self.assertEqual(results, [42])

    def test_producer_consumer_pipeline(self):
        q = BoundedQueue(3)
        produced = []
        consumed = []

        def producer():
            for i in range(5):
                q.put(i)
                produced.append(i)

        def consumer():
            for _ in range(5):
                consumed.append(q.get())

        t1 = threading.Thread(target=producer)
        t2 = threading.Thread(target=consumer)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        self.assertEqual(produced, list(range(5)))
        self.assertEqual(consumed, list(range(5)))

if __name__ == '__main__':
    unittest.main()
