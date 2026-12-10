# Create two classes:
# 1. Person with a constructor containing name and a method display_name().
# 2. Student inherits from Person.
# 3. Student constructor should contain name and roll_no.
# 4. Use super() to call the parent constructor.
# 5. Display the student's name and roll number.

class Person:
    def __init__(self,name):
        self.name = name

    def display_name(self):
        print("Name = ",self.name)  

class Student(Person):
    def __init__(self,name,roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def display(self):
        print("Name = ",self.name)
        print("Roll No = ",self.roll_no)    

s1 = Student("Amar",45)
s1.display()        

