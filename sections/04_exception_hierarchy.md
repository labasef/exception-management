# Exception Types and Hierarchy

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

## Using Exception Hierarchy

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

[← Previous: What is an Exception](03_what_is_exception.md) | [Back to Menu](../README.md) | [Next: Basic Exception Handling →](05_basic_exception_handling.md)
