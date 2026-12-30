import pandas as pd

data = {
    'RollNo': [1, 2, 3, 4],
    'Name': ['Amit', 'Riya', 'Rahul', 'Sneha'],
    'Marks': [85, 90, 75, 95]
}

df = pd.DataFrame(data)

print("Student Records:")
print(df)

print("\nFirst Two Records:")
print(df.head(2))

print("\nData Information:")
print(df.describe())