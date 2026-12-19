import unittest
import time
from solution import debounce

class TestDebounce(unittest.TestCase):
    def test_single_call_after_wait(self):
        calls = []
        def func(x):
            calls.append(x)
        debounced = debounce(func, 0.1)
        debounced(1)
        self.assertEqual(calls, [])
        time.sleep(0.2)
        self.assertEqual(calls, [1])

    def test_multiple_calls_within_wait_only_last(self):
        calls = []
        def func(x):
            calls.append(x)
        debounced = debounce(func, 0.1)
        debounced(1)
        time.sleep(0.05)
        debounced(2)
        time.sleep(0.05)
        debounced(3)
        time.sleep(0.2)
        self.assertEqual(calls, [3])

    def test_calls_spaced_out_execute_each(self):
        calls = []
        def func(x):
            calls.append(x)
        debounced = debounce(func, 0.1)
        debounced(1)
        time.sleep(0.2)
        debounced(2)
        time.sleep(0.2)
        self.assertEqual(calls, [1, 2])

    def test_keyword_arguments(self):
        calls = []
        def func(a, b=0):
            calls.append((a, b))
        debounced = debounce(func, 0.1)
        debounced(1, b=2)
        time.sleep(0.2)
        self.assertEqual(calls, [(1, 2)])

if __name__ == '__main__':
    unittest.main()
