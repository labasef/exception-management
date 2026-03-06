class MyException(Exception):
    pass

class MySubException(MyException):
    pass

class OtherException(ValueError):
    def __init__(self, value):
        super().__init__(f"Invalid value: {value}")
        self.value = value

class OtherSubException(OtherException):
    def __init__(self, value, reason):
        super().__init__(value)
        self.reason = reason


if __name__ == "__main__":
    bad_value = 0
    try:
        try:
            raise OtherSubException(bad_value, "some reason")
        except OtherException as oe:  # catch the base class to handle all derived exceptions
            print(f"Caught OtherException: {oe} with value {oe.value}")
            if oe.__cause__:
                print(f"Original cause: {oe.__cause__}")
            raise MySubException("Raising MySubException from OtherException") from oe  # chaining the exception
    except MyException as me:
        print(f"Caught MyException: {me}")
        if me.__cause__:
            print(f"Original cause: {me.__cause__}")