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


def sum_x(*args, complex_handler=None):
    result = 0
    errs = []
    while args:
        arg, args = args[0], args[1:]  # split tuple
        try:
            # handle the case of complex numbers
            if isinstance(arg, complex):
                if not complex_handler:
                    print(f"No handler was provided for complex numbers, {arg=} will be ignored for summation")
                    raise ValueError(f"Complex number {arg=}")
                else:
                    try:
                        # try to extract a real number from the complex number
                        part = complex_handler(arg)
                        # if the handler returns a complex number, raise an exception
                        if isinstance(part, complex):
                            raise ValueError(f"Complex handler should not return a complex number, got {part=}")
                        result += part
                    except Exception as e:  # catch any exception raised by the handler or summation
                        print(f"Complex number {arg=} could not be handled:", e)
                        raise
            else:
                result += arg
        except:
            errs.append(arg)
    if errs:
        raise NumberException(f"Some arguments could not be summed: {errs}", result)
    return result


def main():
    # args contains non-number values and complex numbers
    args = (1, 2, 3, "z", 4, 5, 4 + 3j, 6, 7, 8, 9, 10, "x")
    handlers = [abs, lambda x: x.real, lambda x: x.imag, lambda x: x.conjugate(), None, str]
    for i, handler in enumerate(handlers):
        print(f"\nTest with complex handler {i}")
        try:
            result = sum_x(*args, complex_handler=handler)
            header = "Full success!"
        except NumberException as ne:
            result = ne.number
            header = f"Partial success: {ne}"
        print(f"{header=} {result=}")


if __name__ == "__main__":
    main()
