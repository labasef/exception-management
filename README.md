# Python Error Handling: A Comprehensive Guide

## Table of Contents

1. [Introduction](#introduction)
2. [Why Handle Exceptions](#why-handle-exceptions)
3. [What is an Exception](#what-is-an-exception)
4. [Exception Types and Hierarchy](#exception-types-and-hierarchy)
5. [Basic Exception Handling with try-except](#basic-exception-handling-with-try-except)
6. [stdout and stderr](#stdout-and-stderr)
7. [Exception Chaining](#exception-chaining)
8. [Traceback Analysis](#traceback-analysis)
9. [Custom Exceptions](#custom-exceptions)
10. [Best Practices](#best-practices)
11. [Advanced Topics](#advanced-topics)

---

## Introduction

Error handling is a critical aspect of writing robust, maintainable Python code. When a program encounters an unexpected condition, Python raises an **exception**—a special object that represents the error. Understanding how to handle, chain, and analyze exceptions is essential for debugging and maintaining production code.

---

## Why Handle Exceptions

### 1. **Prevent Program Crashes**
Without exception handling, an unhandled exception will terminate the entire program. Proper handling allows graceful degradation:

```python
# Without exception handling - program crashes
result = int("not a number")  # Raises ValueError

# With exception handling - program continues
try:
    result = int("not a number")
except ValueError:
    result = 0  # Default value
    print("Invalid input, using default value")
```

### 2. **Recover from Errors**
Exceptions allow you to detect problems and recover or take alternative actions:

```python
try:
    with open("data.txt", "r") as f:
        data = f.read()
except FileNotFoundError:
    data = ""  # Use empty string if file doesn't exist
    print("File not found, using empty data")
```

### 3. **Provide Better User Feedback**
Instead of cryptic error messages, you can provide meaningful feedback:

```python
try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise ValueError("Age cannot be negative")
except ValueError as e:
    print(f"Invalid input: {e}")
except KeyboardInterrupt:
    print("Input cancelled by user")
```

### 4. **Clean Up Resources**
The `finally` block ensures resources are released regardless of success or failure:

```python
f = None
try:
    f = open("file.txt", "r")
    data = f.read()
except FileNotFoundError:
    print("File not found")
finally:
    if f:
        f.close()  # Always closes, even if exception occurs
```

Or better yet, use context managers (with statement):

```python
try:
    with open("file.txt", "r") as f:  # Automatically closes file
        data = f.read()
except FileNotFoundError:
    print("File not found")
```

### 5. **Log Errors for Debugging**
Exception handling allows you to log detailed information for later analysis:

```python
import logging

try:
    risky_operation()
except Exception as e:
    logging.error("Operation failed", exc_info=True)  # Includes full traceback
```

---

## What is an Exception

### Definition

An **exception** is an event that occurs during the execution of a program that disrupts the normal flow. It's represented by an object that contains:

- **Exception Type**: The class of the exception (e.g., `ValueError`, `FileNotFoundError`)
- **Message**: A descriptive string explaining what went wrong
- **Traceback**: Information about where and how the error occurred

### Example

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

### Common Built-in Exceptions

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

## Exception Types and Hierarchy

Python exceptions form an inheritance hierarchy. Understanding this allows you to catch groups of related exceptions:

```
BaseException
├── SystemExit
├── KeyboardInterrupt
└── Exception
    ├── StopIteration
    ├── ArithmeticError
    │   ├── FloatingPointError
    │   ├── OverflowError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── TypeError
    ├── ValueError
    ├── RuntimeError
    └── ... (many more)
```

### Using Exception Hierarchy

Catch more specific exceptions first, then more general ones:

```python
try:
    risky_operation()
except ValueError:  # Specific
    print("Invalid value")
except TypeError:   # Specific
    print("Wrong type")
except Exception:   # General
    print("Unknown error")
```

**Important**: Don't catch `BaseException` or broad exceptions unless necessary, as this can hide important errors:

```python
# Bad - catches everything including system errors
try:
    risky_operation()
except BaseException:
    print("Something went wrong")

# Better - catches application errors
try:
    risky_operation()
except Exception:
    print("Something went wrong")
```

---

## Basic Exception Handling with try-except

### Structure

```python
try:
    # Code that might raise an exception
    risky_code()
except SpecificException as e:
    # Handle specific exception
    print(f"Caught: {e}")
except AnotherException:
    # Handle another exception
    print("Different error occurred")
except Exception as e:
    # Catch all other exceptions (fallback)
    print(f"Unexpected error: {e}")
else:
    # Executes only if NO exception occurred
    print("Success!")
finally:
    # Always executes, regardless of exceptions
    print("Cleanup code")
```

### Examples

#### Catching Single Exception

```python
try:
    age = int(input("Enter age: "))
except ValueError:
    print("Please enter a valid number")
```

#### Catching Multiple Exceptions

```python
try:
    file = open("data.txt", "r")
    data = int(file.read())
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("File contents are not a number")
```

#### Catching Exception Groups

```python
try:
    risky_operation()
except (ValueError, TypeError, KeyError):  # Catch any of these
    print("One of these errors occurred")
```

#### Using else Clause

```python
try:
    result = int(input("Enter number: "))
except ValueError:
    print("Invalid input")
else:
    print(f"You entered: {result}")  # Only if no exception
```

#### Using finally Clause

```python
file = None
try:
    file = open("data.txt", "r")
    data = file.read()
except FileNotFoundError:
    print("File not found")
finally:
    if file:
        file.close()  # Always executed
```

---

## stdout and stderr

### Understanding Output Streams

Python has two main output streams:

- **`stdout` (Standard Output)**: Used for normal program output
- **`stderr` (Standard Error)**: Used for error messages and diagnostics

Both typically display to the console, but they can be redirected independently.

### Using stdout and stderr

```python
import sys

# Write to stdout (normal output)
print("Normal output")
sys.stdout.write("Also normal output\n")

# Write to stderr (error output)
print("Error message", file=sys.stderr)
sys.stderr.write("Diagnostic info\n")
```

### Redirection in Shell

```bash
# Run Python script
python script.py

# Redirect stdout to file, stderr to console
python script.py > output.txt

# Redirect stderr to file, stdout to console
python script.py 2> errors.txt

# Redirect both to file
python script.py > output.txt 2>&1

# Discard stderr
python script.py 2>/dev/null
```

### Exception Printing Streams

When an exception occurs, Python writes the traceback to **stderr** by default:

```python
import traceback
import sys

try:
    x = 1 / 0
except ZeroDivisionError:
    # These print to stderr:
    traceback.print_exc()
    traceback.print_exc(file=sys.stderr)
    
    # This prints to stdout:
    traceback.print_exc(file=sys.stdout)
```

### Logging with stderr

When using the logging module, errors are typically written to stderr:

```python
import logging

# Configure logging
logging.basicConfig(level=logging.ERROR)

try:
    x = 1 / 0
except ZeroDivisionError:
    # Logs to stderr by default
    logging.error("Division by zero occurred", exc_info=True)
```

---

## Exception Chaining

### What is Exception Chaining?

Exception chaining allows you to preserve the original exception while raising a new one. This is useful when you want to:
- Transform a low-level exception into a domain-specific one
- Add context without losing the original error
- Create a chain of related errors

### Two Types of Chaining

#### 1. **Explicit Chaining with `from`**

Use the `from` keyword to indicate the original cause:

```python
try:
    file = open("data.txt", "r")
except FileNotFoundError as e:
    raise RuntimeError("Unable to load configuration") from e
```

This shows: "The above exception was the direct cause of the following exception"

Accessing the cause:
```python
try:
    file = open("data.txt", "r")
except FileNotFoundError as e:
    raise RuntimeError("Config error") from e
except RuntimeError as e:
    print(f"Exception: {e}")
    print(f"Cause: {e.__cause__}")  # Access original exception
```

#### 2. **Implicit Chaining**

When an exception occurs during exception handling, the new exception automatically links to the original:

```python
try:
    try:
        x = 1 / 0
    except ZeroDivisionError:
        y = int("invalid")  # Another exception during handling
except ValueError as e:
    print(f"Current exception: {e}")
    print(f"Context (implicit): {e.__context__}")  # Original ZeroDivisionError
```

### Suppressing Exception Chains

Use `from None` to hide the original exception (use sparingly):

```python
try:
    file = open("data.txt", "r")
except FileNotFoundError:
    raise RuntimeError("Config not found") from None  # Hides the FileNotFoundError
```

### Exception Chain Attributes

Every exception has attributes for tracking chains:

```python
try:
    raise ValueError("Original")
except ValueError as e:
    try:
        raise TypeError("New error") from e
    except TypeError as e2:
        print(f"Exception: {e2}")
        print(f"__cause__: {e2.__cause__}")        # Explicit cause (from e)
        print(f"__context__: {e2.__context__}")    # Implicit context
        print(f"__suppress_context__: {e2.__suppress_context__}")  # Whether to show context
```

### Practical Example: Custom Exception Chain

```python
class DataProcessor:
    def load_data(self, filename):
        try:
            with open(filename, "r") as f:
                return f.read()
        except FileNotFoundError as e:
            raise ValueError(f"Data file '{filename}' not found") from e
    
    def process(self, filename):
        try:
            data = self.load_data(filename)
            return int(data)
        except ValueError as e:
            raise RuntimeError("Failed to process data") from e

# Usage
processor = DataProcessor()
try:
    result = processor.process("data.txt")
except RuntimeError as e:
    print(f"Error: {e}")
    print(f"Original cause: {e.__cause__}")
    print(f"Root cause: {e.__cause__.__cause__}")  # Can trace back chain
```

---

## Traceback Analysis

### What is a Traceback?

A **traceback** is a detailed report of where and how an exception occurred. It shows:
- The sequence of function calls that led to the error
- The file and line number of each call
- The actual code at each level

### Reading a Traceback

```python
def divide(a, b):
    return a / b

def calculate():
    return divide(10, 0)

calculate()
```

Output:
```
Traceback (most recent call last):
  File "script.py", line 10, in <module>
    calculate()
  File "script.py", line 8, in calculate
    return divide(10, 0)
  File "script.py", line 5, in divide
    return a / b
ZeroDivisionError: division by zero
```

**Reading from bottom to top**:
1. The **exception type and message** at the bottom
2. The **call stack** above it, showing the sequence of calls

### Accessing Traceback Information

```python
import traceback
import sys

try:
    1 / 0
except ZeroDivisionError:
    # Get current exception info
    exc_type, exc_value, exc_tb = sys.exc_info()
    
    print(f"Type: {exc_type.__name__}")
    print(f"Value: {exc_value}")
    
    # Get traceback frames
    for frame_summary in traceback.extract_tb(exc_tb):
        print(f"File: {frame_summary.filename}")
        print(f"Function: {frame_summary.name}")
        print(f"Line: {frame_summary.lineno}")
        print(f"Code: {frame_summary.line}")
```

### Formatting Tracebacks

```python
import traceback
import sys

try:
    1 / 0
except ZeroDivisionError:
    # Print full traceback
    traceback.print_exc()
    
    # Get traceback as string
    tb_string = traceback.format_exc()
    
    # Format just the exception
    exc_type, exc_value, _ = sys.exc_info()
    exc_only = traceback.format_exception_only(exc_type, exc_value)
    print("".join(exc_only))
```

### Traceback Inspection Example

```python
import traceback
import sys

def analyze_traceback():
    try:
        def level_3():
            raise ValueError("Error at level 3")
        
        def level_2():
            level_3()
        
        def level_1():
            level_2()
        
        level_1()
    except ValueError:
        exc_type, exc_value, exc_tb = sys.exc_info()
        
        # Walk through traceback
        print("Traceback frames:")
        tb = exc_tb
        frame_count = 0
        while tb is not None:
            frame = tb.tb_frame
            frame_count += 1
            print(f"\nFrame {frame_count}:")
            print(f"  File: {frame.f_code.co_filename}")
            print(f"  Function: {frame.f_code.co_name}")
            print(f"  Line: {tb.tb_lineno}")
            print(f"  Variables: {list(frame.f_locals.keys())}")
            tb = tb.tb_next

analyze_traceback()
```

### Limiting Traceback Output

```python
import traceback
import sys

try:
    1 / 0
except ZeroDivisionError:
    # Print only last 2 frames
    traceback.print_exc(limit=2)
    
    # Format with limit
    exc_type, exc_value, exc_tb = sys.exc_info()
    tb_list = traceback.format_tb(exc_tb, limit=1)
    print("".join(tb_list))
```

### Chained Exception Tracebacks

When exceptions are chained, the traceback shows both:

```python
try:
    try:
        1 / 0
    except ZeroDivisionError:
        raise ValueError("Processing error") from ZeroDivisionError()
except ValueError:
    traceback.print_exc()
```

Output shows:
- The original `ZeroDivisionError` with its traceback
- The message "The above exception was the direct cause of the following exception:"
- The `ValueError` with its traceback

---

## Custom Exceptions

### Creating Custom Exceptions

```python
class CustomError(Exception):
    """Base custom exception"""
    pass

class ValidationError(CustomError):
    """Raised when validation fails"""
    pass

class ProcessingError(CustomError):
    """Raised during processing"""
    pass
```

### Exceptions with Additional Data

```python
class DatabaseError(Exception):
    def __init__(self, operation, details):
        super().__init__(f"Database {operation} failed: {details}")
        self.operation = operation
        self.details = details

# Usage
try:
    # Simulate database error
    raise DatabaseError("INSERT", "Duplicate key")
except DatabaseError as e:
    print(f"Operation: {e.operation}")
    print(f"Details: {e.details}")
    print(f"Message: {e}")
```

### Exception Hierarchy for Domain Logic

```python
class ApplicationError(Exception):
    """Base application exception"""
    pass

class ConfigurationError(ApplicationError):
    """Configuration-related errors"""
    pass

class ValidationError(ApplicationError):
    """Data validation errors"""
    pass

class DataProcessingError(ApplicationError):
    """Data processing errors"""
    pass

# Usage
try:
    # Code that validates user input
    if not user_input:
        raise ValidationError("User input required")
except ValidationError:
    print("Please provide input")
except ApplicationError:
    print("Application error occurred")
```

---

## Best Practices

### 1. **Be Specific with Exceptions**

```python
# Bad - too broad
try:
    risky_operation()
except:
    print("Error occurred")

# Good - specific exception
try:
    risky_operation()
except ValueError as e:
    print(f"Invalid value: {e}")
except FileNotFoundError:
    print("File not found")
except Exception as e:
    logging.error(f"Unexpected error: {e}", exc_info=True)
```

### 2. **Use Context Managers for Resource Management**

```python
# Bad - manual cleanup
f = None
try:
    f = open("file.txt")
    data = f.read()
finally:
    if f:
        f.close()

# Good - automatic cleanup
with open("file.txt") as f:
    data = f.read()
```

### 3. **Log Exceptions with Full Context**

```python
import logging

# Bad - no context
except Exception:
    print("Error occurred")

# Good - full traceback
except Exception:
    logging.error("Operation failed", exc_info=True)
```

### 4. **Use Exception Chaining for Context**

```python
# Bad - loses original error
try:
    database_operation()
except DatabaseError:
    raise RuntimeError("Cannot complete request")

# Good - preserves chain
try:
    database_operation()
except DatabaseError as e:
    raise RuntimeError("Cannot complete request") from e
```

### 5. **Define Custom Exceptions for Your Domain**

```python
# Good - domain-specific exceptions
class PaymentError(Exception):
    pass

class InsufficientFundsError(PaymentError):
    pass

class PaymentGatewayError(PaymentError):
    pass

try:
    process_payment()
except InsufficientFundsError:
    print("Account has insufficient funds")
except PaymentGatewayError:
    print("Payment service temporarily unavailable")
except PaymentError:
    print("Payment processing failed")
```

### 6. **Avoid Bare except Clause**

```python
# Bad - catches everything including KeyboardInterrupt and SystemExit
try:
    risky_operation()
except:
    print("Error")

# Good - catches application exceptions
try:
    risky_operation()
except Exception:
    print("Error")

# Better - be specific
try:
    risky_operation()
except ValueError:
    print("Invalid value")
except FileNotFoundError:
    print("File not found")
```

### 7. **Re-raise Exceptions When Appropriate**

```python
try:
    risky_operation()
except ValueError as e:
    # Handle locally
    log_error(e)
    # Re-raise if it's critical
    if is_critical(e):
        raise  # Re-raise the same exception
```

---

## Advanced Topics

### 1. **Custom Exception Context**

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

### 2. **Exception Groups (Python 3.11+)**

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

### 3. **Using sys.excepthook for Global Error Handling**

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

### 4. **Context Managers for Error Handling**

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

### 5. **Exception Handling in Decorators**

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

### 6. **Stack Inspection for Debugging**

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

### 7. **Retry Decorator for Transient Failures**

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
