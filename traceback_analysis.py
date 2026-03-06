"""
Traceback Analysis Demonstration

This module demonstrates various techniques for analyzing, inspecting, and
working with Python tracebacks and exception information.
"""

import traceback
import sys


class CustomError(Exception):
    """Custom exception for demonstration"""
    pass


def level_three():
    """Deepest level of call stack"""
    raise CustomError("Error occurred at level 3")


def level_two():
    """Middle level of call stack"""
    level_three()


def level_one():
    """Top level of call stack"""
    level_two()


def demonstrate_basic_traceback():
    """Basic traceback printing and capture"""
    print("\n=== Basic Traceback Demonstration ===")
    try:
        level_one()
    except CustomError:
        # Print full traceback to console
        print("\n1. Using traceback.print_exc():")
        traceback.print_exc()  # prints the traceback of the current exception to stderr (not stdout)

        # Capture traceback as a string
        print("\n2. Using traceback.format_exc():")
        tb_string = traceback.format_exc()  # returns the traceback as a string
        print(tb_string)

        # Print only the exception message
        print("\n3. Exception message only:")
        exc_info = sys.exc_info()
        print(f"Exception type: {exc_info[0].__name__}")
        print(f"Exception value: {exc_info[1]}")


def demonstrate_traceback_inspection():
    """Inspect traceback objects and extract information"""
    print("\n=== Traceback Inspection ===")
    try:
        level_one()
    except CustomError:
        exc_type, exc_value, exc_tb = sys.exc_info()

        # Get traceback frames
        print("\n1. Traceback frames:")
        frame_count = 0
        tb = exc_tb
        while tb is not None:
            frame = tb.tb_frame
            frame_count += 1
            print(f"\nFrame {frame_count}:")
            print(f"  File: {frame.f_code.co_filename}")
            print(f"  Function: {frame.f_code.co_name}")
            print(f"  Line number: {tb.tb_lineno}")
            print(f"  Local variables: {list(frame.f_locals.keys())}")
            tb = tb.tb_next

        # Extract formatted frames
        print("\n2. Formatted stack trace:")
        stack_summary = traceback.extract_tb(exc_tb)
        for frame_summary in stack_summary:
            print(f"  {frame_summary.filename}:{frame_summary.lineno} in {frame_summary.name}")
            if frame_summary.line:
                print(f"    {frame_summary.line}")


def demonstrate_exception_chaining():
    """Demonstrate analysis of chained exceptions"""
    print("\n=== Exception Chaining Analysis ===")
    try:
        try:
            raise ValueError("Original error")
        except ValueError as e:
            raise CustomError("Wrapped error") from e
    except CustomError:
        exc_type, exc_value, exc_tb = sys.exc_info()

        print("\n1. Current exception:")
        print(f"  Type: {exc_type.__name__}")
        print(f"  Message: {exc_value}")

        print("\n2. Exception cause (__cause__):")
        if exc_value.__cause__:
            print(f"  Type: {type(exc_value.__cause__).__name__}")
            print(f"  Message: {exc_value.__cause__}")

        print("\n3. Exception context (__context__):")
        if exc_value.__context__:
            print(f"  Type: {type(exc_value.__context__).__name__}")
            print(f"  Message: {exc_value.__context__}")

        print("\n4. Full chain with format_exception_only():")
        for exc in traceback.format_exception_only(exc_type, exc_value):
            print(exc.rstrip())


def demonstrate_traceback_formatting():
    """Demonstrate various traceback formatting options"""
    print("\n=== Traceback Formatting Options ===")
    try:
        level_one()
    except CustomError:
        exc_type, exc_value, exc_tb = sys.exc_info()

        # Format with limit
        print("\n1. Limited format (last 2 frames):")
        limited = traceback.format_tb(exc_tb, limit=2)
        for line in limited:
            print(line.rstrip())

        # Full exception format
        print("\n2. Full exception with traceback:")
        full = traceback.format_exception(exc_type, exc_value, exc_tb)
        print("".join(full).rstrip())

        # Only exception info (no traceback)
        print("\n3. Exception info only:")
        exc_only = traceback.format_exception_only(exc_type, exc_value)
        print("".join(exc_only).rstrip())


def demonstrate_walk_traceback():
    """Demonstrate walking through traceback"""
    print("\n=== Walking Through Traceback ===")
    try:
        level_one()
    except CustomError:
        exc_type, exc_value, exc_tb = sys.exc_info()

        print("\n1. Using traceback.walk_tb():")
        for frame, lineno in traceback.walk_tb(exc_tb):
            print(f"  Frame: {frame.f_code.co_name} at line {lineno}")
            print(f"    File: {frame.f_code.co_filename}")

        print("\n2. Using FrameSummary:")
        for frame_summary in traceback.extract_tb(exc_tb):
            print(f"  {frame_summary.filename}:{frame_summary.lineno}")
            print(f"    Function: {frame_summary.name}")
            print(f"    Code: {frame_summary.line}")


def demonstrate_custom_handler():
    """Demonstrate a custom exception handler"""
    print("\n=== Custom Exception Handler ===")

    def custom_handler(exc_type, exc_value, exc_tb):
        """Custom exception handler that logs detailed information"""
        print(f"\n[CUSTOM HANDLER] Exception caught!")
        print(f"Type: {exc_type.__name__}")
        print(f"Value: {exc_value}")
        print(f"Location: {exc_tb.tb_frame.f_code.co_filename}:{exc_tb.tb_lineno}")

        # Format and print traceback
        print("\nFull traceback:")
        traceback.print_exception(exc_type, exc_value, exc_tb)

    # Install custom handler
    old_handler = sys.excepthook
    sys.excepthook = custom_handler

    try:
        print("Demonstrating custom exception hook...")
        # This would trigger the custom handler if uncaught
        # level_one()  # Uncomment to test
    finally:
        # Restore original handler
        sys.excepthook = old_handler


def demonstrate_traceback_capture():
    """Demonstrate capturing traceback for later analysis"""
    print("\n=== Traceback Capture and Storage ===")

    captured_exceptions = []

    for i in range(3):
        try:
            if i == 0:
                raise ValueError(f"Error {i}")
            elif i == 1:
                raise TypeError(f"Error {i}")
            else:
                raise RuntimeError(f"Error {i}")
        except Exception:
            # Capture exception info
            captured_exceptions.append({
                'type': sys.exc_info()[0],
                'value': sys.exc_info()[1],
                'traceback': traceback.format_exc(),
                'info': sys.exc_info()
            })

    print("\n1. Analyzing captured exceptions:")
    for idx, exc_data in enumerate(captured_exceptions):
        print(f"\nCaptured exception {idx + 1}:")
        print(f"  Type: {exc_data['type'].__name__}")
        print(f"  Message: {exc_data['value']}")
        print(f"  Formatted:\n{exc_data['traceback']}")


def main():
    """Run all demonstrations"""
    print("=" * 60)
    print("TRACEBACK ANALYSIS DEMONSTRATION")
    print("=" * 60)

    demonstrate_basic_traceback()
    demonstrate_traceback_inspection()
    demonstrate_exception_chaining()
    demonstrate_traceback_formatting()
    demonstrate_walk_traceback()
    demonstrate_custom_handler()
    demonstrate_traceback_capture()

    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()

