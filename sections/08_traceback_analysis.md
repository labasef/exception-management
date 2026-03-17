# Traceback Analysis

## What is a Traceback?

A **traceback** is a detailed report of where and how an exception occurred. It shows:
- The sequence of function calls that led to the error
- The file and line number of each call
- The actual code at each level

## Reading a Traceback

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

## Accessing Traceback Information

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

## Formatting Tracebacks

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

## Traceback Inspection Example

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

## Limiting Traceback Output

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

## Chained Exception Tracebacks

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

[← Previous: Exception Chaining](07_exception_chaining.md) | [Back to Menu](../README.md) | [Next: Custom Exceptions →](09_custom_exceptions.md)
