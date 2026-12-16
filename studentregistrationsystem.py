import logging
logging.basicConfig(
    filename="student.log",
    level=logging.ERROR
)
class InvalidAgeError(Exception):
    pass
def register(age):
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")
    return "Registration Successful"
try:
    age = int(input("Enter Age: "))
    result = register(age)
except ValueError:
    print("Enter a valid number")
except InvalidAgeError as e:
    print("Custom Error:", e)
    logging.error(e)
else:
    print(result)
finally:
    print("Registration Process Completed")
def first():
    second()
def second():
    raise ValueError("Error from second function")
try:
    first()
except ValueError as e:
    print("Propagated Error:", e)
try:
    numbers = [10, 20]
    print(numbers[5])
except IndexError:
    print("Index Error")
except Exception:
    print("General Exception")
with open("sample.txt", "w") as f:
    f.write("Python Exception Handling")
print("File handled successfully")
