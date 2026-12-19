# Create a class named Student.
# Create a constructor accepting name and marks.
# Create a method named check_marks().
# If marks are greater than 100 or less than 0, raise a ValueError.
# Handle the exception using try and except.
# If marks are valid, display the student's name and marks.

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def check_marks(self):
        try:
            if self.marks > 100 or self.marks < 0:
                raise ValueError

            print("Name = ",self.name)
            print("Marks = ",self.marks)
            
        except ValueError:
            print("Marks are not valid")

s1 = Student("Aman",55)
s1.check_marks()                    