class NumberException(Exception):
    """
    Exception raised when a non-number is found
    Inherits from Exception
    """
    def __init__(self, message, number):
        # Call the base class constructor with the parameters it needs
        super().__init__(message)
        # Now for you can add custom code and attributes
        self.number = number


def sum_4(*args):
    """
    Sum all arguments with error handling: prints a warning if a non-number is found
    raise exception at the end with the partial result and the values in error
    :param args: tuple of values to sum
    :return: the sum of all arguments
    :raises NumberException: if at least one non-number is found, the result is passed as the number attribute
    """
    result = 0
    errs = []
    while args:
        arg, args = args[0], args[1:]  # split tuple
        try:
            result += arg
        except TypeError:
            errs.append(arg)
    if errs:
        raise NumberException(f"Some arguments could not be summed: {errs}", result)
    return result


def main():
    # args contains non-number values
    args = (1, 2, 3, "z", 4, 5, 6, 7, 8, 9, 10, "x")
    try:
        result = sum_4(*args)
        header = "Full success!"
    except NumberException as ne:
        result = ne.number
        header = f"Partial success: {ne}"
    print(f"{header=} {result=}")


if __name__ == "__main__":
    main()
