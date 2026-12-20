class InvalidAgeError(Exception):
    pass

def set_age(age):
    if not 0 <= age <= 120:
        raise InvalidAgeError(f"{age} is not a valid age")
    return age

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    except TypeError as error:
        print("Bad types:", error)
        return None
    else:
        return result
    finally:
        print("divide() finished")

print(divide(10, 2))
print(divide(1, 0))

try:
    set_age(200)
except InvalidAgeError as error:
    print("Error:", error)
