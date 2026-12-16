import matplotlib.pyplot as plt

subjects = ["Python", "Java", "DBMS", "DSA"]
marks = [85, 90, 75, 95]

plt.bar(subjects, marks)

plt.title("Subject-wise Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.show()