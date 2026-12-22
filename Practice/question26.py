# Create a class Employee with:
# 1. Constructor accepting employee ID, name and salary.
# 2. A method to calculate annual salary.
# 3. A method to display employee details and annual salary.
# Create an object and display the details.

class Employee:
    def __init__(self,employee_id,name,salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def annual_salary(self):
        annual_salary = self.salary * 12     
        return annual_salary

    def display(self):
        print("Employee ID = ",self.employee_id)
        print("Name = ",self.name)
        print("Salary = ",self.salary)
        print("Annual Salary = ",self.annual_salary())

e1 = Employee(101,"Ram",23000)    
e1.display()     