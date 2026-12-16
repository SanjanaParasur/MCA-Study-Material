import pandas as pd

data = {
    "Name": ["Amit", "Sneha", "Rahul", "Priya"],
    "Python": [80, 90, 70, 95],
    "Java": [75, 85, 65, 90],
    "DBMS": [85, 95, 75, 88]
}

df = pd.DataFrame(data)

df["Average"] = df[["Python", "Java", "DBMS"]].mean(axis=1)

print("Student Marks:")
print(df)

print("\nClass Average:")
print(df["Average"].mean())

print("\nTopper:")
print(df.loc[df["Average"].idxmax()])