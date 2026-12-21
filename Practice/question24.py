# Write a Python program using try and except to:
# 1. Store a = 20 and b = 0.
# 2. Divide a by b.
# 3. Handle ZeroDivisionError.
# 4. Display "Cannot divide by zero".

try:
    a = 20
    b = 0
    result = a / b
except ZeroDivisionError:
    print("Cannot divide by zero")    