import unittest
from solution import retry_with_backoff


class TestRetryWithBackoff(unittest.TestCase):

    def test_success_first_try(self):
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            return 42

        result = retry_with_backoff(
            func,
            max_retries=3,
            sleep=lambda delay: None,
        )
        self.assertEqual(result, 42)
        self.assertEqual(calls, 1)

    def test_retries_until_success(self):
        calls = 0
        delays = []

        def func():
            nonlocal calls
            calls += 1
            if calls < 3:
                raise ValueError("fail")
            return "ok"

        result = retry_with_backoff(
            func,
            max_retries=3,
            base_delay=1.0,
            max_delay=10.0,
            exceptions=(ValueError,),
            backoff_factor=2.0,
            sleep=delays.append,
        )
        self.assertEqual(result, "ok")
        self.assertEqual(calls, 3)
        self.assertEqual(delays, [1.0, 2.0])

    def test_exhaust_retries_raises_last_exception(self):
        calls = 0
        delays = []

        def func():
            nonlocal calls
            calls += 1
            raise ValueError("always")

        with self.assertRaises(ValueError) as ctx:
            retry_with_backoff(
                func,
                max_retries=2,
                base_delay=1.0,
                max_delay=10.0,
                exceptions=(ValueError,),
                backoff_factor=2.0,
                sleep=delays.append,
            )
        self.assertEqual(ctx.exception.args[0], "always")
        self.assertEqual(calls, 3)
        self.assertEqual(delays, [1.0, 2.0])

    def test_no_retry_for_non_matching_exception(self):
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            raise TypeError("not caught")

        with self.assertRaises(TypeError):
            retry_with_backoff(
                func,
                max_retries=3,
                base_delay=1.0,
                exceptions=(ValueError,),
                sleep=lambda delay: None,
            )
        self.assertEqual(calls, 1)

    def test_max_retries_zero(self):
        calls = 0

        def func():
            nonlocal calls
            calls += 1
            raise RuntimeError("boom")

        with self.assertRaises(RuntimeError):
            retry_with_backoff(
                func,
                max_retries=0,
                exceptions=(RuntimeError,),
                sleep=lambda delay: None,
            )
        self.assertEqual(calls, 1)

    def test_delay_is_capped(self):
        calls = 0
        delays = []

        def func():
            nonlocal calls
            calls += 1
            raise ValueError("x")

        with self.assertRaises(ValueError):
            retry_with_backoff(
                func,
                max_retries=3,
                base_delay=1.0,
                max_delay=5.0,
                exceptions=(ValueError,),
                backoff_factor=10.0,
                sleep=delays.append,
            )
        self.assertEqual(calls, 4)
        self.assertEqual(delays, [1.0, 5.0, 5.0])


if __name__ == "__main__":
    unittest.main()
