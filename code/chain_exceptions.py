import logging
import traceback

def chain_normal():
    # between the two exceptions:
    # "During handling of the above exception, another exception occurred:"
    try:
        open("database.sqlite")
    except OSError:
        raise RuntimeError("unable to handle error")


def chain_from():
    # between the two exceptions:
    # "The above exception was the direct cause of the following exception:"
    try:
        open("database.sqlite")
    except OSError as e:
        raise RuntimeError("unable to handle error") from e  # indicates that the exception was caused by the exception e


def chain_from_none():
    # only the runtime error is shown
    try:
        open("database.sqlite")
    except OSError:
        raise RuntimeError("unable to handle error") from None  # breaks the exception chain


def main(func):
    logging.info(f"Running {func.__name__}...")
    try:
        func()
    except Exception as e:
        logging.error(f"Caught exception", exc_info=e)
        #traceback.print_exc()

if __name__ == "__main__":
    main(chain_from_none)