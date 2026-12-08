class Student:
    def __init__(self, marks):
        self.__marks = 0
        self.set_marks(marks)

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

s = Student(85)
s.set_marks(90)
print("Student Marks:", s.get_marks())