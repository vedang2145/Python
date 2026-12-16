# Write a Python program to:
# 1. Create a class Calculator.
# 2. Create a method divide() that accepts two numbers.
# 3. Use try and except to handle division by zero.
# 4. Display the division result if no exception occurs.
# 5. Display "Cannot divide by zero" if an exception occurs.

class Calculator:
    def divide(self,a,b):
        try:
            result = a / b
            print("Result = ",result)
        except ZeroDivisionError:
            print("Cannot divide by zero")    


c1 = Calculator()
c1.divide(34,5)                
c1.divide(55,0)