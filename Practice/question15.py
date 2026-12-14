class Student:
    def __init__(self,name,roll_no,salary):
        self.name = name
        self.roll_no = roll_no
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self,salary):
        self.__salary = salary  

    def display(self):
        print("Name = ",self.name)
        print("Roll No = ",self.roll_no)
        print("Salary = ",self.__salary)

s1 = Student("Amar",32,3000)    
print("Old Salary = ",s1.get_salary()) 
s1.set_salary(45000)
print("New Salary = ",s1.get_salary())
s1.display()