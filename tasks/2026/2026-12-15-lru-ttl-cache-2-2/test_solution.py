import unittest
import time
from solution import LRUTTLCache

class TestLRUTTLCache(unittest.TestCase):
    def test_basic_put_get(self):
        cache = LRUTTLCache(2)
        cache.put(1, 'a', 10)
        cache.put(2, 'b', 10)
        self.assertEqual(cache.get(1), 'a')
        self.assertEqual(cache.get(2), 'b')
        self.assertEqual(cache.get(3), -1)

    def test_ttl_expiry(self):
        cache = LRUTTLCache(2)
        cache.put(1, 'a', 0.1)
        time.sleep(0.2)
        self.assertEqual(cache.get(1), -1)

    def test_lru_eviction(self):
        cache = LRUTTLCache(2)
        cache.put(1, 'a', 10)
        cache.put(2, 'b', 10)
        cache.get(1)  # 1 is most recent
        cache.put(3, 'c', 10)  # should evict key 2
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(1), 'a')
        self.assertEqual(cache.get(3), 'c')

    def test_update_ttl(self):
        cache = LRUTTLCache(2)
        cache.put(1, 'a', 0.1)
        cache.put(1, 'a', 10)  # reset TTL
        time.sleep(0.2)
        self.assertEqual(cache.get(1), 'a')

    def test_expired_does_not_count_for_capacity(self):
        cache = LRUTTLCache(2)
        cache.put(1, 'a', 0.1)
        time.sleep(0.2)
        cache.put(2, 'b', 10)  # expired 1 removed, only 2 remains
        cache.put(3, 'c', 10)  # capacity 2, no eviction needed
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(2), 'b')
        self.assertEqual(cache.get(3), 'c')

    def test_negative_ttl_immediate_expiry(self):
        cache = LRUTTLCache(1)
        cache.put(1, 'a', -5)
        self.assertEqual(cache.get(1), -1)

if __name__ == '__main__':
    unittest.main()
