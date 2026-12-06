# Create a class named Product:
# 1. Constructor with product_id, name, price and quantity.
# 2. Create a method calculate_total() to calculate price × quantity.
# 3. Create a method display() to display product details and total amount.
# 4. Create one object and call both methods.

class Product:
    def __init__(self,product_id,name,price,quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        total = self.price * self.quantity    
        return total 

    def display(self):
        print("Product Id = ",self.product_id)
        print("Name = ",self.name)
        print("Price = ",self.price)
        print("Quantity = ",self.quantity)
        print("Total = ",self.calculate_total())

p1 = Product(101,"Raj",1000,2)
p1.display()            