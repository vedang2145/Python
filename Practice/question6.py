# Create a class named Division:
# 1. Create a method divide(a, b).
# 2. Perform division of a by b.
# 3. Handle ZeroDivisionError using try-except.
# 4. Display the result or an appropriate error message.

class Division:
    def divide(self,a,b):
        try:
            result = a / b
            print("Result = ",result)
        except ZeroDivisionError:
            print("Cannot divide by zero")

d1 = Division()
d1.divide(10,4)
d1.divide(56,0)            


        


        