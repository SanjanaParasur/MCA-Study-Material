import pandas as pd

data = {
    'Name': ['Amit', 'Riya', 'Rahul', 'Sneha'],
    'Marks': [65, 90, 75, 95]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Filter students having marks above 75
print("\nStudents scoring above 75:")
print(df[df['Marks'] > 75])

# Sort students by marks
print("\nSorted by Marks:")
print(df.sort_values(by='Marks', ascending=False))