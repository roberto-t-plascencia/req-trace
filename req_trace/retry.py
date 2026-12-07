"""Retry flaky calls (an LLM or a REST API). Practice problem 5."""

import time
from typing import Callable, TypeVar

T = TypeVar("T")


def with_retry(
    fn: Callable[[], T],
    attempts: int = 3,
    base_delay: float = 0.5,
    retry_on: tuple[type[BaseException], ...] = (ConnectionError, TimeoutError),
    sleep: Callable[[float], None] = time.sleep,
) -> T:
    """Call fn() and return its result, retrying on the exceptions in `retry_on`.

    - Wait base_delay * 2**i seconds after failed attempt i (0.5, 1.0, 2.0, ...),
      using the `sleep` function passed in (the tests pass a fake one).
    - Re-raise the last exception after `attempts` failures.
    - Don't retry exceptions outside `retry_on`; let them raise at once.
    """
    for i in range(attempts):
        try:
            return fn()                     # call the function and return its result
        except retry_on:
            if i == attempts - 1:
                raise                        # last attempt: re-raise the same error
            sleep(base_delay * 2**i)                     # wait base_delay * 2**i seconds