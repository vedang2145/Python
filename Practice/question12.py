# Create a class called InvalidAgeError that inherits from Exception.

# Create another class called Person with a method check_age().

# Requirements:
# 1. If age is less than 18, raise InvalidAgeError.
# 2. If age is 18 or above, print "Eligible".
# 3. Use try and except to handle the custom exception.
# 4. Display the appropriate message.
class InvalidAgeError(Exception):
    pass

class Person:

    def __init__(self, age):
        self.age = age

    def check_age(self):
        try:
            if self.age < 18:
                raise InvalidAgeError("Age is not valid")

            print("Age is valid")

        except InvalidAgeError:
            print("Age is not valid")

p1 = Person(25)
p1.check_age()