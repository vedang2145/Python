# Create a class named Student:
# 1. Create a class variable college = "IMCC".
# 2. Create a constructor with name and roll_no.
# 3. Create a display() method to display student details.
# 4. Create a class method change_college() to update the college name.
# 5. Display the updated college name using the class method.

class Student:
    college = "IMCC"

    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Name = ",self.name)
        print("Roll No = ",self.roll_no)

    @classmethod
    def change_college(cls):
        cls.college = "New College"

s1 = Student("Ram",24)    
s1.display()
Student.change_college()
print("Updated College = ",Student.college)
