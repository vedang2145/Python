class Employee:
    def __init__(self):
        self.emp_id = 101
        self.name = "Panu Bhau"

    def display(self):
        print("Employee ID : ",self.emp_id)
        print("Employee Name : ",self.name)

e1 = Employee()
e1.display()            