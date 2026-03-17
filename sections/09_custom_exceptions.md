# Custom Exceptions

## Creating Custom Exceptions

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

## Exceptions with Additional Data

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

## Exception Hierarchy for Domain Logic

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

[← Previous: Traceback Analysis](08_traceback_analysis.md) | [Back to Menu](../README.md) | [Next: Best Practices →](10_best_practices.md)
