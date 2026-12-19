# Write a Python program to:
# 1. Create a class named Calculator.
# 2. Create a method calculate() that accepts two numbers.
# 3. Perform addition, subtraction and multiplication.
# 4. Handle TypeError using try and except.
# 5. Display the results if the operations are successful.

class Calculator:
    def calculate(self,a,b):
        try:
            addition = a + b
            print("Addition = ",addition)

            subtraction = a - b
            print("Subtraction = ",subtraction)

            multiplication = a * b
            print("Multiplication = ",multiplication)

        except TypeError:
            print("Cannot Divide")

c1 = Calculator()
c1.calculate(38,2)                