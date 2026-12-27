import time
from typing import Any, Callable, Tuple, Type


def retry_with_backoff(
    func: Callable[[], Any],
    *,
    max_retries: int = 3,
    base_delay: float = 0.1,
    max_delay: float = 60.0,
    exceptions: Tuple[Type[BaseException], ...] = (Exception,),
    backoff_factor: float = 2.0,
    sleep: Callable[[float], None] = time.sleep,
) -> Any:
    """Call func with retries and exponential backoff.

    On a matching exception, wait before retrying. The first retry waits
    base_delay seconds, the second waits base_delay * backoff_factor, and so
    on. The delay is capped at max_delay.

    Returns whatever func returns. If all attempts fail, the last exception is
    re-raised.
    """
    attempts = 0
    while True:
        try:
            return func()
        except exceptions as exc:
            attempts += 1
            if attempts > max_retries:
                raise
            delay = base_delay * (backoff_factor ** (attempts - 1))
            sleep(min(delay, max_delay))
