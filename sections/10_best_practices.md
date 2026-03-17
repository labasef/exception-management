# Best Practices

## 1. **Be Specific with Exceptions**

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

## 2. **Use Context Managers for Resource Management**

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

## 3. **Log Exceptions with Full Context**

```python
import logging

# Bad - no context
except Exception:
    print("Error occurred")

# Good - full traceback
except Exception:
    logging.error("Operation failed", exc_info=True)
```

## 4. **Use Exception Chaining for Context**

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

## 5. **Define Custom Exceptions for Your Domain**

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

## 6. **Avoid Bare except Clause**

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

## 7. **Re-raise Exceptions When Appropriate**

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

[← Previous: Custom Exceptions](09_custom_exceptions.md) | [Back to Menu](../README.md) | [Next: Advanced Topics →](11_advanced_topics.md)
