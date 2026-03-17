# Why Handle Exceptions

## 1. **Prevent Program Crashes**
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

## 2. **Recover from Errors**
Exceptions allow you to detect problems and recover or take alternative actions:

```python
try:
    with open("data.txt", "r") as f:
        data = f.read()
except FileNotFoundError:
    data = ""  # Use empty string if file doesn't exist
    print("File not found, using empty data")
```

## 3. **Provide Better User Feedback**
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

## 4. **Clean Up Resources**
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

## 5. **Log Errors for Debugging**
Exception handling allows you to log detailed information for later analysis:

```python
import logging

try:
    risky_operation()
except Exception as e:
    logging.error("Operation failed", exc_info=True)  # Includes full traceback
```

---

[← Previous: Introduction](01_introduction.md) | [Back to Menu](../README.md) | [Next: What is an Exception →](03_what_is_exception.md)
