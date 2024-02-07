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


def sum_3(*args):
    """
    Sum all arguments with error handling: Stop sum and raise exception if a non-number is found
    :param args: tuple of values to sum
    :return: the sum of all arguments
    :raises NumberException: if a non-number is found, the partial result is passed as the number attribute
    """
    result = 0
    while args:
        arg, args = args[0], args[1:]  # split tuple
        try:
            result += arg
        except TypeError:
            # raise exception if a non-number is found
            # the exception will be propagated to the caller
            # partial result is passed in the exception
            raise NumberException(f"Aborted execution: Cannot sum non-number: {arg}, "
                                  f"remaining arguments to sum: {args}", result)
    return result


def main():
    # args contains non-number values
    args = (1, 2, 3, "z", 4, 5, 6, 7, 8, 9, 10, "x")
    try:
        result = sum_3(*args)
        header = "Full success!"
    except NumberException as ne:
        result = ne.number
        header = f"Partial success: {ne}"
    print(f"{header=} {result=}")


if __name__ == "__main__":
    main()
