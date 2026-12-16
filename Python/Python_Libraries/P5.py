import pandas as pd

data = {
    "Name": ["Amit", "Sneha", "Rahul", "Priya", "Neha"],
    "Marks": [65, 92, 45, 95, 78]
}

df = pd.DataFrame(data)

print("All Students:")
print(df)

print("\nStudents Scoring Above 75:")
result = df[df["Marks"] > 75]
print(result)

print("\nStudents Who Passed (Marks >= 40):")
passed = df[df["Marks"] >= 40]
print(passed)