import pandas as pd

data = {
    "Name": ["Amit", "Sneha", "Rahul", "Priya"],
    "Age": [21, 22, 20, 21],
    "Marks": [85, 92, 76, 95]
}

df = pd.DataFrame(data)

print("Student Records:")
print(df)

print("\nFirst Two Records:")
print(df.head(2))

print("\nData Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())