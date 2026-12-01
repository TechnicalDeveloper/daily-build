import unittest
from unittest.mock import patch
from solution import RetryPolicy

class TestRetryPolicy(unittest.TestCase):

    def test_success_on_first_attempt(self):
        policy = RetryPolicy(max_retries=3)
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            return 42

        with patch('solution.time.sleep') as mock_sleep:
            result = policy.run(func)
        self.assertEqual(result, 42)
        self.assertEqual(calls, 1)
        mock_sleep.assert_not_called()

    def test_success_after_retries(self):
        policy = RetryPolicy(max_retries=3, base_delay=0.1, backoff_factor=2.0, max_delay=1.0)
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            if calls < 3:
                raise ValueError("transient error")
            return "ok"

        with patch('solution.time.sleep') as mock_sleep:
            result = policy.run(func)
        self.assertEqual(result, "ok")
        self.assertEqual(calls, 3)
        self.assertEqual(mock_sleep.call_count, 2)
        # first retry delay: 0.1 * 2^0 = 0.1
        # second retry delay: 0.1 * 2^1 = 0.2
        self.assertEqual(mock_sleep.call_args_list[0][0][0], 0.1)
        self.assertEqual(mock_sleep.call_args_list[1][0][0], 0.2)

    def test_exhaust_retries_raises(self):
        policy = RetryPolicy(max_retries=2, base_delay=0.1, backoff_factor=2.0, max_delay=1.0)
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            raise RuntimeError("always fails")

        with patch('solution.time.sleep') as mock_sleep:
            with self.assertRaises(RuntimeError):
                policy.run(func)
        self.assertEqual(calls, 3)  # initial + 2 retries
        self.assertEqual(mock_sleep.call_count, 2)
        # delay capped at max_delay? not needed here

    def test_max_retries_zero_no_retry(self):
        policy = RetryPolicy(max_retries=0, base_delay=0.1)
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            raise ValueError("fail")

        with patch('solution.time.sleep') as mock_sleep:
            with self.assertRaises(ValueError):
                policy.run(func)
        self.assertEqual(calls, 1)
        mock_sleep.assert_not_called()

    def test_delay_capping(self):
        policy = RetryPolicy(max_retries=3, base_delay=1.0, backoff_factor=10.0, max_delay=5.0)
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            if calls < 4:
                raise Exception("boom")
            return "done"

        with patch('solution.time.sleep') as mock_sleep:
            policy.run(func)
        # delays: retry1: 1*10^0=1, retry2: 1*10^1=10 -> capped 5, retry3: 1*10^2=100 -> capped 5
        self.assertEqual(mock_sleep.call_args_list[0][0][0], 1.0)
        self.assertEqual(mock_sleep.call_args_list[1][0][0], 5.0)
        self.assertEqual(mock_sleep.call_args_list[2][0][0], 5.0)

    def test_keyboard_interrupt_not_retried(self):
        policy = RetryPolicy(max_retries=3)
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            raise KeyboardInterrupt

        with patch('solution.time.sleep') as mock_sleep:
            with self.assertRaises(KeyboardInterrupt):
                policy.run(func)
        self.assertEqual(calls, 1)
        mock_sleep.assert_not_called()

if __name__ == '__main__':
    unittest.main()
