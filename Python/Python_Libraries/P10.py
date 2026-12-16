import matplotlib.pyplot as plt

subjects = ["Python", "Java", "DBMS", "DSA"]
marks = [85, 90, 75, 95]

plt.pie(
    marks,
    labels=subjects,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Subject-wise Marks Distribution")
plt.show()