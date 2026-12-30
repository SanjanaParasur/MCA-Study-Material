import matplotlib.pyplot as plt

# Pie Chart
subjects = ['Python', 'Java', 'SQL', 'DSA']
marks = [85, 75, 90, 80]

plt.figure(figsize=(6, 4))
plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title("Subject Marks Distribution")
plt.show()

# Histogram
ages = [18, 19, 20, 20, 21, 21, 22, 22, 23, 24]

plt.figure(figsize=(6, 4))
plt.hist(ages, bins=5, edgecolor='black')
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()