# Exception Chaining

## What is Exception Chaining?

Exception chaining allows you to preserve the original exception while raising a new one. This is useful when you want to:
- Transform a low-level exception into a domain-specific one
- Add context without losing the original error
- Create a chain of related errors

## Two Types of Chaining

### 1. **Explicit Chaining with `from`**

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

### 2. **Implicit Chaining**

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

## Suppressing Exception Chains

Use `from None` to hide the original exception (use sparingly):

```python
try:
    file = open("data.txt", "r")
except FileNotFoundError:
    raise RuntimeError("Config not found") from None  # Hides the FileNotFoundError
```

## Exception Chain Attributes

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

## Practical Example: Custom Exception Chain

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

[← Previous: stdout and stderr](06_stdout_stderr.md) | [Back to Menu](../README.md) | [Next: Traceback Analysis →](08_traceback_analysis.md)
