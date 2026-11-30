# Question 1: Create a Python class named Student.

# Requirements:
# 1. Create a class named Student.
# 2. Create a constructor __init__().
# 3. Store student_id, name and course.
# 4. Create an object and display the student's details.

class Student:
    def __init__(self,student_id,name,course):
        self.student_id = student_id
        self.name = name
        self.course = course

    def display(self):
        print("Student ID = ",self.student_id)
        print("Student Name = ",self.name)
        print("Student Course = ",self.course)    

s1 = Student(101,"Ajay","Bca")
s1.display()
        