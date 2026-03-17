# What is an Exception

## Definition

An **exception** is an event that occurs during the execution of a program that disrupts the normal flow. It's represented by an object that contains:

- **Exception Type**: The class of the exception (e.g., `ValueError`, `FileNotFoundError`)
- **Message**: A descriptive string explaining what went wrong
- **Traceback**: Information about where and how the error occurred

## Example

```python
try:
    x = 1 / 0  # Division by zero
except ZeroDivisionError as e:
    print(f"Exception Type: {type(e).__name__}")
    print(f"Message: {e}")
    print(f"Args: {e.args}")
```

Output:
```
Exception Type: ZeroDivisionError
Message: division by zero
Args: ('division by zero',)
```

## Common Built-in Exceptions

| Exception | Cause |
|-----------|-------|
| `ValueError` | Invalid value for a function |
| `TypeError` | Wrong data type |
| `IndexError` | Index out of range |
| `KeyError` | Dictionary key not found |
| `FileNotFoundError` | File doesn't exist |
| `ZeroDivisionError` | Division by zero |
| `AttributeError` | Attribute doesn't exist |
| `NameError` | Variable not defined |
| `RuntimeError` | Generic runtime error |
| `ImportError` | Import fails |

---

[← Previous: Why Handle Exceptions](02_why_handle_exceptions.md) | [Back to Menu](../README.md) | [Next: Exception Hierarchy →](04_exception_hierarchy.md)
