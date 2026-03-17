
def sum_0(*args):
    """
    Sum all arguments with no error handling
    :param args: tuple of values to sum
    :return: the sum of all arguments
    """
    result = 0
    while args:
        arg, args = args[0], args[1:]  # split tuple
        result += arg
    return result


def main():
    # args contains non-number values
    args = (1, 2, 3, "z", 4, 5, 6, 7, 8, 9, 10, "x")
    result = sum_0(*args)
    print(result)


if __name__ == "__main__":
    main()
