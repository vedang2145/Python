class employee:
    def __init__(self,emp_id,name):
        self.emp_id = emp_id
        self.name = name

    def display(self):
        print("Employee ID : ",self.emp_id)
        print("Employee Name : ",self.name)

e1 = employee(101,"Vedang")
e2 = employee(102,"Pranav")

e1.display()
e2.display()
