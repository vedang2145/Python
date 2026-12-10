# Create a class named Book:
# 1. Constructor with price.
# 2. Create two Book objects.
# 3. Use the __add__() method to add the prices of two books.
# 4. Display the total price using the + operator.

class Book:
    def __init__(self,price):
        self.price = price

    def __add__(self,value):
        return self.price + value.price

b1 = Book(500)
b2 = Book(200)
total = b1 + b2
print(total)            