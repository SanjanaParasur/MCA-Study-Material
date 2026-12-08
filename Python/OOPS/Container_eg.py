class Student:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name

    def display(self):
        print(self.roll, self.name)


class Classroom:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def display(self):
        for item in self.items:
            item.display()


a = Student(101, "Amit")
b = Student(102, "Rahul")

c = Classroom()
c.add(a)
c.add(b)

c.display()