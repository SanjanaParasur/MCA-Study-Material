class MCA:
    def __init__(self, name, rollno, marks):
        self.name=name
        self.rollno=rollno
        self.__marks=marks

    def setmarks(self, marks):
        try:
            if marks < 0 or marks > 100:
                raise Exception("Invalid Marks")
        except Exception as e:
            print(e)
        else:
            self.__marks=marks

    def getmarks(self):
        return self.__marks

    def display(self):
        print("student name :", self.name)
        print("Roll no:", self.rollno)


s1=MCA("Sanjana",98,20)
s2=MCA("Atharv", 101,90)
s1.display()
s2.display()
s1.setmarks(97)
print(s1.getmarks())
s2.setmarks(105)
print(s2.getmarks())

