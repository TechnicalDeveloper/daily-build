import unittest
from unittest.mock import patch
from solution import TokenBucketRateLimiter

class TestTokenBucketRateLimiter(unittest.TestCase):
    def setUp(self):
        self.current_time = 0.0
        self.mock = patch('time.monotonic', side_effect=lambda: self.current_time)
        self.mock.start()
        self.addCleanup(self.mock.stop)

    def test_initial_burst_allowed(self):
        limiter = TokenBucketRateLimiter(rate=2, capacity=5)
        self.assertTrue(limiter.allow(5))
        self.assertFalse(limiter.allow(1))

    def test_refill_over_time(self):
        limiter = TokenBucketRateLimiter(rate=1, capacity=3)
        self.assertTrue(limiter.allow(3))
        self.current_time += 1.0
        self.assertTrue(limiter.allow(1))
        self.assertFalse(limiter.allow(1))

    def test_deny_when_empty(self):
        limiter = TokenBucketRateLimiter(rate=0.5, capacity=1)
        self.assertTrue(limiter.allow(1))
        self.assertFalse(limiter.allow(1))

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            TokenBucketRateLimiter(rate=0)
        with self.assertRaises(ValueError):
            TokenBucketRateLimiter(rate=1, capacity=0)
        limiter = TokenBucketRateLimiter(rate=1)
        with self.assertRaises(ValueError):
            limiter.allow(0)

    def test_default_capacity_equals_rate(self):
        limiter = TokenBucketRateLimiter(rate=2)
        self.assertTrue(limiter.allow(2))
        self.assertFalse(limiter.allow(1))

if __name__ == '__main__':
    unittest.main()
