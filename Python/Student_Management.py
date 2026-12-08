#Student management
class Student:
    def __init__(self, name, roll, course):
        self.name = name 
        self.roll = roll 
        self.course = course
    
    def display(self):
        print(self.name, self.roll, self.course)
a = Student("Amit", 101, "MCA")
a.display()