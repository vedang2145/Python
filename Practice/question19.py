# Write a Python program to:
# 1. Create a class named Division.
# 2. Create a method calculate() that accepts two numbers.
# 3. Perform division inside a try block.
# 4. Handle ZeroDivisionError using except.
# 5. Display the division result or an appropriate error message.

class Division:
    def calculate(self,a,b):
        try:
            result = a / b
            print("Result = ",result)
        
        except ZeroDivisionError:
            print("Cannot divide by zero")    
            
d1 = Division()
d1.calculate(10,6)
d1.calculate(34,0)
