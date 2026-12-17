# Write a Python program to:
# 1. Create a class named Student.
# 2. Create a constructor that accepts the student's name and marks.
# 3. Create a method named check_marks().
# 4. If marks are greater than 100 or less than 0, raise a ValueError.
# 5. Handle the exception using try and except.
# 6. If marks are valid, display the student's name and marks.

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def check_marks(self):
        try:
            if self.marks > 100 or self.marks < 0:
                raise ValueError
        except ValueError:
            print("Marks are not valid")  

    def display(self):
        print("Name = ",self.name)
        print("Marks = ",self.marks)         

s1 = Student("Ajay",67)
s1.check_marks()
s1.display()        
                