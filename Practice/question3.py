# Create a class named BankAccount:
# 1. Constructor with account_no and balance.
# 2. Make balance a private attribute.
# 3. Create a getter method to access the balance.
# 4. Create a setter method to update the balance. Accept only a balance greater than or equal to zero.
# 5. Display the updated balance.

class BankAccount:
    def __init__(self,account_no,balance):
        self.account_no = account_no
        self.__balance = balance

    def get_balance(self):
        return self.__balance 

    def set_balance(self,balance):
        if balance >= 0:
            self.__balance = balance   
        else:
            print("Invalid Balance")

    def display(self):
        print("Account No = ",self.account_no)
        print("Balance = ",self.__balance)

b1 = BankAccount(100,95000)
print("Old Balance = ",b1.get_balance())
b1.set_balance(80000)
print("New Balance = ",b1.get_balance())         
b1.display()          