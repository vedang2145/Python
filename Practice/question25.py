# Write a Python program to:
# 1. Store age = "abc".
# 2. Convert age into an integer using int().
# 3. Handle ValueError using try-except.
# 4. Print "Invalid age" if an exception occurs.

try:
    age ="abc"
    age = int(age)
    print(age)
except ValueError:
    print("Invalid Age")    