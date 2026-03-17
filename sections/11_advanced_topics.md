# Advanced Topics

## 1. **Custom Exception Context**

```python
class DetailedException(Exception):
    def __init__(self, message, context=None):
        super().__init__(message)
        self.context = context

try:
    raise DetailedException("Operation failed", context={"user_id": 123, "action": "update"})
except DetailedException as e:
    print(f"Error: {e}")
    print(f"Context: {e.context}")
```

## 2. **Exception Groups (Python 3.11+)**

```python
# Multiple unrelated exceptions can be grouped
try:
    # Multiple operations that fail independently
    raise ExceptionGroup("batch errors", [
        ValueError("Invalid value"),
        TypeError("Wrong type"),
        RuntimeError("Runtime issue")
    ])
except ExceptionGroup as eg:
    for exc in eg.exceptions:
        print(f"Caught: {type(exc).__name__}: {exc}")
```

## 3. **Using sys.excepthook for Global Error Handling**

```python
import sys
import traceback

def custom_excepthook(exc_type, exc_value, exc_tb):
    """Custom global exception handler"""
    print(f"[GLOBAL ERROR] {exc_type.__name__}: {exc_value}")
    traceback.print_exception(exc_type, exc_value, exc_tb)

sys.excepthook = custom_excepthook

# Now all uncaught exceptions use the custom handler
raise ValueError("This will use custom handler")
```

## 4. **Context Managers for Error Handling**

```python
from contextlib import contextmanager

@contextmanager
def safe_operation():
    """Context manager that handles exceptions"""
    try:
        print("Starting operation")
        yield
    except Exception as e:
        print(f"Error occurred: {e}")
        # Handle or re-raise
    finally:
        print("Cleaning up")

# Usage
with safe_operation():
    1 / 0  # This will be caught and logged
```

## 5. **Exception Handling in Decorators**

```python
import functools
import logging

def handle_exceptions(func):
    """Decorator that handles exceptions in a function"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logging.error(f"Error in {func.__name__}: {e}", exc_info=True)
            return None  # Or re-raise, or return default value
    return wrapper

@handle_exceptions
def risky_function():
    return 1 / 0

result = risky_function()  # Error logged, returns None
```

## 6. **Stack Inspection for Debugging**

```python
import inspect
import traceback

def get_caller_info():
    """Get information about the caller"""
    frame = inspect.currentframe().f_back
    print(f"Called from: {frame.f_code.co_filename}")
    print(f"Function: {frame.f_code.co_name}")
    print(f"Line: {frame.f_lineno}")

def log_call_stack():
    """Log the entire call stack"""
    for frame_info in inspect.stack():
        print(f"{frame_info.filename}:{frame_info.lineno} in {frame_info.function}")
```

## 7. **Retry Decorator for Transient Failures**

The `retry` decorator in `retry_decorator.py` retries synchronous or asynchronous
functions when specific exceptions occur.

```python
from retry_decorator import retry

@retry(ValueError, tries=3, delay=0.5)
def flaky_operation():
    # ... do work that may transiently fail ...
    return "ok"
```

A runnable example is available in `retry_demo.py`.

---

[← Previous: Best Practices](10_best_practices.md) | [Back to Menu](../README.md)
