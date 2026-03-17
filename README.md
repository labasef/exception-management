# Python Error Handling: A Comprehensive Guide

This is a comprehensive resource for understanding exception handling in Python. The guide is organized into focused sections, each exploring a different aspect of error handling.

## Quick Navigation

| Topic | File |
|-------|------|
| **Introduction** | [sections/01_introduction.md](sections/01_introduction.md) |
| **Why Handle Exceptions** | [sections/02_why_handle_exceptions.md](sections/02_why_handle_exceptions.md) |
| **What is an Exception** | [sections/03_what_is_exception.md](sections/03_what_is_exception.md) |
| **Exception Hierarchy** | [sections/04_exception_hierarchy.md](sections/04_exception_hierarchy.md) |
| **Basic Exception Handling** | [sections/05_basic_exception_handling.md](sections/05_basic_exception_handling.md) |
| **stdout and stderr** | [sections/06_stdout_stderr.md](sections/06_stdout_stderr.md) |
| **Exception Chaining** | [sections/07_exception_chaining.md](sections/07_exception_chaining.md) |
| **Traceback Analysis** | [sections/08_traceback_analysis.md](sections/08_traceback_analysis.md) |
| **Custom Exceptions** | [sections/09_custom_exceptions.md](sections/09_custom_exceptions.md) |
| **Best Practices** | [sections/10_best_practices.md](sections/10_best_practices.md) |
| **Advanced Topics** | [sections/11_advanced_topics.md](sections/11_advanced_topics.md) |

## Overview

Error handling is a critical aspect of writing robust, maintainable Python code. When a program encounters an unexpected condition, Python raises an **exception**—a special object that represents the error. Understanding how to handle, chain, and analyze exceptions is essential for debugging and maintaining production code.

### Key Concepts

- **Exception Handling**: Gracefully managing errors using try-except blocks
- **Exception Chaining**: Preserving error context and cause information
- **Traceback Analysis**: Understanding where and why errors occur
- **Custom Exceptions**: Creating domain-specific error types
- **Best Practices**: Writing resilient, maintainable exception handling code

---

## Why Handle Exceptions

Exception handling is essential for writing robust code. The main reasons include:

1. **Prevent Program Crashes**: Handle errors gracefully instead of terminating
2. **Recover from Errors**: Detect problems and take alternative actions
3. **Provide User Feedback**: Give meaningful error messages instead of cryptic ones
4. **Clean Up Resources**: Ensure cleanup happens with `finally` blocks or context managers
5. **Log Errors**: Record detailed information for debugging

For detailed examples and explanations, see [sections/02_why_handle_exceptions.md](sections/02_why_handle_exceptions.md).

---

## What is an Exception?

An **exception** is an object that represents an error or unusual condition. It contains:
- **Exception Type**: The class (e.g., `ValueError`, `FileNotFoundError`)
- **Message**: A description of what went wrong
- **Traceback**: Where and how the error occurred

For more details and common exceptions, see [sections/03_what_is_exception.md](sections/03_what_is_exception.md).

---

## Exception Types and Hierarchy

Python exceptions form an inheritance tree under `BaseException`. The most important to know are:
- `Exception` - Base class for application errors (preferred to catch)
- `ValueError` - Invalid value
- `TypeError` - Wrong data type
- `FileNotFoundError` - File doesn't exist
- `ZeroDivisionError` - Division by zero

For the full hierarchy and examples, see [sections/04_exception_hierarchy.md](sections/04_exception_hierarchy.md).

---

## Basic Exception Handling with try-except

The basic structure for exception handling:

```python
try:
    # Code that might raise an exception
    risky_code()
except SpecificException as e:
    # Handle the error
    print(f"Error: {e}")
else:
    # Executes only if no exception
    print("Success!")
finally:
    # Always executes
    print("Cleanup")
```

For comprehensive examples, see [sections/05_basic_exception_handling.md](sections/05_basic_exception_handling.md).

---

## stdout and stderr

Python has two output streams:
- **`stdout`**: Normal program output
- **`stderr`**: Error messages and diagnostics

They can be redirected independently in the shell. Exceptions write to stderr by default.

For details on usage and redirection, see [sections/06_stdout_stderr.md](sections/06_stdout_stderr.md).

---

## Exception Chaining

**Exception chaining** preserves the original error while raising a new one:

```python
try:
    file = open("data.txt")
except FileNotFoundError as e:
    raise RuntimeError("Cannot load config") from e
```

This maintains the error context using `__cause__` and `__context__` attributes.

For full details and examples, see [sections/07_exception_chaining.md](sections/07_exception_chaining.md).

---

## Traceback Analysis

A **traceback** shows the sequence of function calls that led to an error. It helps you:
- Find where the error occurred
- Understand the call stack
- Debug issues more effectively

Python provides tools like `traceback.print_exc()` and `sys.exc_info()` to inspect exceptions.

For detailed examples, see [sections/08_traceback_analysis.md](sections/08_traceback_analysis.md).

---

## Custom Exceptions

Create domain-specific exceptions for your application:

```python
class ValidationError(Exception):
    """Raised when validation fails"""
    pass

class DatabaseError(Exception):
    """Raised for database errors"""
    pass
```

This makes code more readable and allows fine-grained error handling.

For complete examples, see [sections/09_custom_exceptions.md](sections/09_custom_exceptions.md).

---

## Best Practices

Key principles for robust exception handling:

1. **Be Specific**: Catch specific exceptions, not broad ones
2. **Use Context Managers**: Let `with` statements handle resource cleanup
3. **Log with Context**: Include full tracebacks when logging errors
4. **Use Exception Chaining**: Preserve error context with `from`
5. **Define Custom Exceptions**: Create domain-specific error types
6. **Avoid Bare except**: Never use bare `except:` - use `except Exception:`
7. **Re-raise When Needed**: Pass errors up the stack when appropriate

For detailed best practices, see [sections/10_best_practices.md](sections/10_best_practices.md).

---

## Advanced Topics

Advanced techniques include:

- **Exception Groups**: Bundle multiple exceptions (Python 3.11+)
- **Custom Exception Context**: Add metadata to exceptions
- **sys.excepthook**: Global exception handling
- **Context Managers**: Custom exception handling with `@contextmanager`
- **Exception Decorators**: Handle exceptions in decorated functions
- **Stack Inspection**: Examine the call stack with `inspect` module
- **Retry Decorators**: Automatically retry failed operations

For examples of these advanced patterns, see [sections/11_advanced_topics.md](sections/11_advanced_topics.md).

---

## Code Examples in this Repository

The `code/` directory contains working examples:

- `custom_exc.py` - Creating custom exceptions
- `chain_exceptions.py` - Exception chaining patterns
- `retry_decorator.py` - Robust retry decorator with async support
- `retry_demo.py` - Demo of the retry decorator in action
- `traceback_analysis.py` - Analyzing and inspecting tracebacks
- `sum_*.py` - Progressive examples of exception handling patterns

---

## Summary

| Concept | Purpose |
|---------|---------|
| **try-except** | Catch and handle exceptions |
| **finally** | Ensure cleanup code runs |
| **else** | Execute code only if no exception |
| **Exception Chaining** | Preserve error context and cause |
| **Traceback** | Understand where errors occur |
| **Custom Exceptions** | Create domain-specific errors |
| **stdout/stderr** | Separate normal and error output |
| **Context Managers** | Manage resources safely |
| **Logging** | Record error information |

Error handling in Python is about writing resilient code that fails gracefully and provides useful information for debugging and recovery.

---

## Additional Resources

- [Python Documentation: Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)
- [Python Documentation: traceback Module](https://docs.python.org/3/library/traceback.html)
- [Python Documentation: Exception Handling](https://docs.python.org/3/tutorial/errors.html)
- [PEP 409: Suppressing exception context](https://www.python.org/dev/peps/pep-0409/)
- [PEP 3134: Exception Chaining and Embedded Tracebacks](https://www.python.org/dev/peps/pep-3134/)
