import pandas as pd

data = {
    "Name": ["Amit", "Sneha", "Rahul", "Priya"],
    "Marks": [85, 92, 76, 95],
    "Age": [21, 22, 20, 21]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nAverage Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])