import unittest
import time
from solution import debounce, throttle

class TestDebounce(unittest.TestCase):
    def test_single_call_debounced(self):
        calls = []
        def record(x):
            calls.append(x)
        debounced = debounce(record, 0.05)
        debounced('a')
        time.sleep(0.1)
        self.assertEqual(calls, ['a'])

    def test_multiple_calls_use_last_args(self):
        calls = []
        def record(x):
            calls.append(x)
        debounced = debounce(record, 0.05)
        for val in ['a', 'b', 'c']:
            debounced(val)
        time.sleep(0.1)
        self.assertEqual(calls, ['c'])
        time.sleep(0.05)  # ensure no extra calls
        self.assertEqual(calls, ['c'])

    def test_wait_zero_executes_immediately(self):
        calls = []
        def record(x):
            calls.append(x)
        debounced = debounce(record, 0)
        debounced('x')
        time.sleep(0.02)
        self.assertEqual(calls, ['x'])

class TestThrottle(unittest.TestCase):
    def test_calls_within_interval_ignored(self):
        calls = []
        def record(x):
            calls.append(x)
        throttled = throttle(record, 0.1)
        throttled(1)
        throttled(2)
        throttled(3)
        self.assertEqual(calls, [1])

    def test_call_after_interval_executes(self):
        calls = []
        def record(x):
            calls.append(x)
        throttled = throttle(record, 0.05)
        throttled(1)
        time.sleep(0.1)
        throttled(2)
        self.assertEqual(calls, [1, 2])

if __name__ == '__main__':
    unittest.main()
