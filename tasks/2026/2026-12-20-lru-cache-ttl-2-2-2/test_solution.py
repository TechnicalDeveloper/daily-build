import unittest
import time
from solution import LRUCache

class TestLRUCache(unittest.TestCase):
    def test_basic_get_put(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        self.assertEqual(cache.get(1), 10)
        self.assertEqual(cache.get(2), 20)
        self.assertEqual(cache.get(3), -1)

    def test_lru_eviction(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.get(1)  # make 1 most recent
        cache.put(3, 30)  # should evict 2
        self.assertEqual(cache.get(1), 10)
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(3), 30)

    def test_ttl_expiry(self):
        cache = LRUCache(2, default_ttl=0.1)
        cache.put(1, 10)
        self.assertEqual(cache.get(1), 10)
        time.sleep(0.2)
        self.assertEqual(cache.get(1), -1)

    def test_ttl_override_and_immediate_expiry(self):
        cache = LRUCache(2, default_ttl=1.0)
        cache.put(1, 10, ttl=0.05)
        time.sleep(0.1)
        self.assertEqual(cache.get(1), -1)
        cache.put(2, 20, ttl=0)  # should not be stored
        self.assertEqual(cache.get(2), -1)

    def test_capacity_zero(self):
        cache = LRUCache(0)
        cache.put(1, 10)
        self.assertEqual(cache.get(1), -1)

if __name__ == '__main__':
    unittest.main()
