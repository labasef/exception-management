from retry_decorator import retry


attempts = 0

@retry(ValueError, tries=5, delay=0.2)
def retry_operation(failures: int = 3) -> str:
    global attempts
    attempts += 1
    if attempts <= failures:  # Simulate a transient failure for the first few attempts
        raise ValueError(f"Transient failure on attempt {attempts}")
    return f"Success on attempt {attempts}"


@retry(TypeError, tries=3, delay=0.1)
def retry_mismatch_operation(failures: int = 3) -> str:
    global attempts
    attempts += 1
    if attempts <= failures:  # Simulate a transient failure for the first few attempts
        raise ValueError("This exception is not retried")
    return f"Success on attempt {attempts}"


def main() -> None:
    global attempts
    try:
        print("=== Testing retry_operation with ValueError ===")
        result = retry_operation()
        print(result)
    except ValueError as exc:
        print(f"Operation failed after retries: {exc}")

    # Reset attempts for the next test
    attempts = 0

    try:
        print("=== Testing retry_operation with failures > retries ===")
        result = retry_operation(failures=5)  # This will exceed the retry limit
        print(result)
    except ValueError as exc:
        print(f"Operation failed after retries: {exc}")

    # Reset attempts for the next test
    attempts = 0

    try:
        print("\n=== Testing retry_mismatch_operation with TypeError ===")
        result = retry_mismatch_operation()
        print(result)
    except ValueError as exc:
        print(f"Operation failed without retries due to exception mismatch: {exc}")


if __name__ == "__main__":
    main()
