import unittest
from unittest.mock import patch
from solution import LRUCacheTTL

class TestLRUCacheTTL(unittest.TestCase):

    def test_basic_get_put(self):
        cache = LRUCacheTTL(2)
        self.assertEqual(cache.get('a'), -1)
        cache.put('a', 1)
        cache.put('b', 2)
        self.assertEqual(cache.get('a'), 1)
        self.assertEqual(cache.get('b'), 2)

    def test_ttl_expiry(self):
        cache = LRUCacheTTL(2)
        with patch('time.time', return_value=1000.0):
            cache.put('key', 'value', ttl=5)
            self.assertEqual(cache.get('key'), 'value')
        with patch('time.time', return_value=1006.0):
            self.assertEqual(cache.get('key'), -1)
            self.assertNotIn('key', cache.cache)

    def test_lru_eviction(self):
        cache = LRUCacheTTL(2)
        cache.put('a', 1)
        cache.put('b', 2)
        cache.get('a')  # 'a' becomes most recent
        cache.put('c', 3)  # evicts 'b' (least recent)
        self.assertEqual(cache.get('a'), 1)
        self.assertEqual(cache.get('b'), -1)
        self.assertEqual(cache.get('c'), 3)

    def test_ttl_combined_with_lru(self):
        cache = LRUCacheTTL(2)
        with patch('time.time', return_value=1000.0):
            cache.put('a', 1, ttl=1)
            cache.put('b', 2)         # b never expires
        with patch('time.time', return_value=1002.0):
            # 'a' expired, cleanup should remove it
            cache.put('c', 3)         # no eviction needed because 'a' is gone
            self.assertEqual(cache.get('a'), -1)
            self.assertEqual(cache.get('b'), 2)
            self.assertEqual(cache.get('c'), 3)

    def test_update_resets_ttl(self):
        cache = LRUCacheTTL(2)
        with patch('time.time', return_value=1000.0):
            cache.put('k', 1, ttl=10)
            cache.put('k', 2, ttl=5)
            # 'k' now expires at 1005, so at 1006 it should be gone
        with patch('time.time', return_value=1004.0):
            self.assertEqual(cache.get('k'), 2)
        with patch('time.time', return_value=1006.0):
            self.assertEqual(cache.get('k'), -1)

if __name__ == '__main__':
    unittest.main()
