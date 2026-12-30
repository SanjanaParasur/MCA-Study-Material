import pandas as pd

data = {
    'Name': ['Amit', 'Riya', 'Rahul', 'Sneha'],
    'Marks': [85, None, 75, None],
    'Age': [21, 22, None, 23]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Replace missing marks with average
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

# Replace missing age with average
df['Age'] = df['Age'].fillna(df['Age'].mean())

print("\nUpdated Data:")
print(df)