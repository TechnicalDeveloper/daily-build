import unittest
from unittest.mock import patch
from solution import retry

class TestRetryDecorator(unittest.TestCase):
    def test_retry_success_after_failures(self):
        attempts = 0
        @retry(max_attempts=3, base_delay=0.1, backoff_factor=2)
        def flaky():
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise RuntimeError("fail")
            return "success"
        
        with patch('solution.time.sleep'):
            result = flaky()
        self.assertEqual(result, "success")
        self.assertEqual(attempts, 3)

    def test_retry_raises_after_all_attempts(self):
        @retry(max_attempts=3, base_delay=0.1, backoff_factor=2)
        def always_fail():
            raise ValueError("boom")
        
        with patch('solution.time.sleep'):
            with self.assertRaises(ValueError) as context:
                always_fail()
        self.assertEqual(str(context.exception), "boom")

    def test_no_retry_on_unmatched_exception(self):
        calls = 0
        @retry(max_attempts=3, base_delay=0.1, exceptions=(TypeError,))
        def bad_raises():
            nonlocal calls
            calls += 1
            raise ValueError("not caught")
        
        with self.assertRaises(ValueError):
            bad_raises()
        self.assertEqual(calls, 1)

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            retry(max_attempts=0)
        with self.assertRaises(ValueError):
            retry(base_delay=0)
        with self.assertRaises(ValueError):
            retry(backoff_factor=0.5)

    def test_backoff_delay_sequence(self):
        @retry(max_attempts=3, base_delay=0.1, backoff_factor=2)
        def always_fail():
            raise RuntimeError("fail")
        
        with patch('solution.time.sleep') as mock_sleep:
            with self.assertRaises(RuntimeError):
                always_fail()
        expected_calls = [0.1, 0.2]
        sleep_calls = [call[0][0] for call in mock_sleep.call_args_list]
        self.assertEqual(sleep_calls, expected_calls)

    def test_jitter_uses_random_uniform(self):
        @retry(max_attempts=2, base_delay=0.1, backoff_factor=2, jitter=True)
        def always_fail():
            raise RuntimeError("fail")
        
        with patch('solution.time.sleep') as mock_sleep:
            with patch('solution.random.uniform', return_value=0.05) as mock_uniform:
                with self.assertRaises(RuntimeError):
                    always_fail()
        mock_uniform.assert_called_once_with(0, 0.1)
        mock_sleep.assert_called_once_with(0.05)

    def test_wraps_preserves_metadata(self):
        @retry(max_attempts=2)
        def my_func():
            """Docstring here"""
            pass
        self.assertEqual(my_func.__name__, "my_func")
        self.assertEqual(my_func.__doc__, "Docstring here")

if __name__ == '__main__':
    unittest.main()
