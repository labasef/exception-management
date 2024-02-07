def sum_1(*args):
    """
    Sum all arguments with error handling: Issue a warning if a non-number is found
    :param args: tuple of values to sum
    :return: the sum of all arguments
    """
    result = 0
    while args:
        arg, args = args[0], args[1:]  # split tuple
        try:
            result += arg
        except TypeError as te:
            # Issue a warning if a non-number is found
            # Ideally, we should use the logging module
            print(f"Cannot sum non-number: {arg}", te)
    return result


def main():
    # args contains non-number values
    args = (1, 2, 3, "z", 4, 5, 6, 7, 8, 9, 10, "x")
    result = sum_1(*args)
    print(result)

    
if __name__ == "__main__":
    main()
