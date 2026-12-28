import unittest
import time
from solution import debounce

class TestDebounce(unittest.TestCase):
    def test_debounce_delays_call(self):
        calls = []
        def target():
            calls.append('called')

        debounced = debounce(target, 50)
        debounced()
        self.assertEqual(len(calls), 0)
        time.sleep(0.08)  # Wait 80ms, should have executed
        self.assertEqual(len(calls), 1)

    def test_debounce_multiple_calls_reset_timer(self):
        calls = []
        def target():
            calls.append('called')

        debounced = debounce(target, 50)
        debounced()
        time.sleep(0.03)  # 30ms
        debounced()
        time.sleep(0.03)  # another 30ms, total 60ms since first, but reset at 30ms
        # Should not have called yet because timer reset
        self.assertEqual(len(calls), 0)
        time.sleep(0.06)  # wait more, total 90ms after second call
        self.assertEqual(len(calls), 1)

    def test_debounce_passes_args_and_kwargs(self):
        captured = []
        def target(*args, **kwargs):
            captured.append((args, kwargs))

        debounced = debounce(target, 50)
        debounced(1, 2, key='value')
        time.sleep(0.08)
        self.assertEqual(len(captured), 1)
        self.assertEqual(captured[0], ((1, 2), {'key': 'value'}))

    def test_debounce_multiple_calls_only_last_args(self):
        captured = []
        def target(x):
            captured.append(x)

        debounced = debounce(target, 50)
        debounced(1)
        time.sleep(0.03)
        debounced(2)
        time.sleep(0.03)
        debounced(3)
        time.sleep(0.08)
        self.assertEqual(captured, [3])

    def test_debounce_no_extra_calls_after_wait(self):
        calls = []
        def target():
            calls.append('called')

        debounced = debounce(target, 30)
        debounced()
        time.sleep(0.05)
        debounced()
        time.sleep(0.05)
        self.assertEqual(len(calls), 2)  # one per each debounce cycle

if __name__ == '__main__':
    unittest.main()
