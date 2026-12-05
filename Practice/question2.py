# Create a class named Employee:
# 1. Constructor with emp_id, name and salary.
# 2. Create a display() method.
# 3. Create two employee objects.
# 4. Display details of both employees.

class Employee:
    def __init__(self,emp_id,name,salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee ID = ",self.emp_id)
        print("Name = ",self.name)
        print("Salary = ",self.salary)

e1 = Employee(101,"Varun",45000)
e2 = Employee(102,"Raj",30000)
e1.display()
e2.display()            