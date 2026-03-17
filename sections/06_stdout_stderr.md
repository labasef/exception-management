# stdout and stderr

## Understanding Output Streams

Python has two main output streams:

- **`stdout` (Standard Output)**: Used for normal program output
- **`stderr` (Standard Error)**: Used for error messages and diagnostics

Both typically display to the console, but they can be redirected independently.

## Using stdout and stderr

```python
import sys

# Write to stdout (normal output)
print("Normal output")
sys.stdout.write("Also normal output\n")

# Write to stderr (error output)
print("Error message", file=sys.stderr)
sys.stderr.write("Diagnostic info\n")
```

## Redirection in Shell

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

## Exception Printing Streams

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

## Logging with stderr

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

[← Previous: Basic Exception Handling](05_basic_exception_handling.md) | [Back to Menu](../README.md) | [Next: Exception Chaining →](07_exception_chaining.md)
