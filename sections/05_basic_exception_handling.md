# Basic Exception Handling with try-except

## Structure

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

## Examples

### Catching Single Exception

```python
try:
    age = int(input("Enter age: "))
except ValueError:
    print("Please enter a valid number")
```

### Catching Multiple Exceptions

```python
try:
    file = open("data.txt", "r")
    data = int(file.read())
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("File contents are not a number")
```

### Catching Exception Groups

```python
try:
    risky_operation()
except (ValueError, TypeError, KeyError):  # Catch any of these
    print("One of these errors occurred")
```

### Using else Clause

```python
try:
    result = int(input("Enter number: "))
except ValueError:
    print("Invalid input")
else:
    print(f"You entered: {result}")  # Only if no exception
```

### Using finally Clause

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

[← Previous: Exception Hierarchy](04_exception_hierarchy.md) | [Back to Menu](../README.md) | [Next: stdout and stderr →](06_stdout_stderr.md)
