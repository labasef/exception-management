import asyncio
import functools
from time import sleep
from typing import Callable, TypeVar, Tuple, Type, Union

T = TypeVar("T")
ExceptionTypes = Union[Type[Exception], Tuple[Type[Exception], ...]]


def _normalize_exceptions(exceptions: ExceptionTypes) -> Tuple[Type[Exception], ...]:
    if isinstance(exceptions, type) and issubclass(exceptions, Exception):
        return (exceptions,)
    if isinstance(exceptions, tuple) and exceptions:
        for exc in exceptions:
            if not isinstance(exc, type) or not issubclass(exc, Exception):
                raise TypeError("exceptions must contain Exception subclasses")
        return exceptions
    raise TypeError("exceptions must be an exception type or a non-empty tuple of exception types")


def _validate_retry_params(tries: int, delay: float) -> None:
    if not isinstance(tries, int) or tries < 1:
        raise ValueError("tries must be an int >= 1")
    if delay < 0:
        raise ValueError("delay must be >= 0")


def retry(
    exceptions: ExceptionTypes,
    /,
    *,
    tries: int = 3,
    delay: float = 1.0,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """
    Retry Decorator for Sync and Async Functions
    Retries the wrapped function up to `tries` attempts if exceptions listed
    in ``exceptions`` are thrown.
    :param tries: Total number of attempts, including the first call.
    :param delay: Seconds to wait between retry attempts.
    :param exceptions: Exception type or tuple of exception types that trigger a retry attempt.
    """
    normalized = _normalize_exceptions(exceptions)
    _validate_retry_params(tries, delay)

    def wrapper(f: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(f)
        def wrapped(*args, **kwargs):
            attempt = 0
            while True:
                try:
                    return f(*args, **kwargs)
                except normalized:
                    attempt += 1
                    if attempt >= tries:
                        raise  # Reraise the last exception if we've exhausted all attempts
                    if delay:
                        sleep(delay)
        return wrapped

    return wrapper

